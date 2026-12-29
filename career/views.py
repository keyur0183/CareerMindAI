from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import FileResponse, Http404, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .charts import build_skills_chart
from .forms import AssessmentForm, EmailOrUsernameAuthenticationForm, ProfileForm, RegistrationForm
from .models import Assessment, Career, EscoOccupation, EscoSkill, UserProfile
from .services import (
    assistant_reply,
    extract_resume_text,
    extract_skills,
    rank_careers,
    rank_cv_careers,
    rank_goal_careers,
    readiness_score,
    serialize_recommendations,
)


def home(request):
    careers = Career.objects.filter(is_active=True)[:6]
    assessments = request.user.career_assessments.all()[:3] if request.user.is_authenticated else []
    return render(request, "index.html", {"careers": careers, "assessments": assessments})


def signup(request):
    if request.user.is_authenticated:
        return redirect("chatbot")
    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your account is ready. Sign in to start your assessment.")
        return redirect("login")
    return render(request, "register.html", {"form": form})


class CareerLoginView(LoginView):
    template_name = "login.html"
    authentication_form = EmailOrUsernameAuthenticationForm
    redirect_authenticated_user = True


@require_POST
def signout(request):
    logout(request)
    messages.success(request, "You have been signed out.")
    return redirect("home")


@login_required
def profile(request):
    user_profile, _ = UserProfile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=user_profile, user=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your profile has been updated.")
        return redirect("profile")

    skills_list = [s.strip() for s in (user_profile.skills or "").split(",") if s.strip()]
    interests_list = [i.strip() for i in (user_profile.interests or "").split(",") if i.strip()]

    all_assessments = list(request.user.career_assessments.all())
    total_assessments = len(all_assessments)
    scores = [a.readiness_score for a in all_assessments]
    latest_assessment = all_assessments[0] if all_assessments else None
    latest_readiness = latest_assessment.readiness_score if latest_assessment else 0
    best_readiness = max(scores) if scores else 0
    avg_readiness = round(sum(scores) / len(scores)) if scores else 0

    latest_top_career = None
    if latest_assessment and latest_assessment.recommendations:
        latest_top_career = latest_assessment.recommendations[0]

    resume_filename = user_profile.resume.name.rsplit("/", 1)[-1] if user_profile.resume else ""
    included_checks = [
        {"label": "Education", "present": bool(user_profile.education.strip()), "detail": user_profile.education or "Not added"},
        {"label": "Field of Study", "present": bool(user_profile.field_of_study.strip()), "detail": user_profile.field_of_study or "Not added"},
        {"label": "Skills", "present": len(skills_list) > 0, "detail": f"{len(skills_list)} skills listed" if skills_list else "Not added"},
        {"label": "Interests", "present": len(interests_list) > 0, "detail": f"{len(interests_list)} interests listed" if interests_list else "Not added"},
        {"label": "Career Goal", "present": bool(user_profile.career_goal.strip()), "detail": user_profile.career_goal or "Not added"},
        {"label": "Bio", "present": bool(user_profile.bio.strip()), "detail": "Added" if user_profile.bio.strip() else "Not added"},
        {"label": "Resume", "present": bool(user_profile.resume), "detail": resume_filename or "Not uploaded"},
    ]
    included_count = sum(1 for item in included_checks if item["present"])
    completeness_pct = round(100 * included_count / len(included_checks))

    return render(request, "profile.html", {
        "form": form,
        "user_profile": user_profile,
        "skills_list": skills_list,
        "interests_list": interests_list,
        "assessments": all_assessments[:15],
        "total_assessments": total_assessments,
        "latest_readiness": latest_readiness,
        "best_readiness": best_readiness,
        "avg_readiness": avg_readiness,
        "latest_top_career": latest_top_career,
        "included_checks": included_checks,
        "included_count": included_count,
        "total_checks": len(included_checks),
        "completeness_pct": completeness_pct,
        "resume_filename": resume_filename,
    })


@login_required
def resume_download(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    if not profile.resume:
        raise Http404("No resume has been uploaded to this profile.")
    try:
        resume_file = profile.resume.open("rb")
    except FileNotFoundError as error:
        raise Http404("The stored resume could not be found.") from error
    return FileResponse(
        resume_file,
        as_attachment=True,
        filename=profile.resume.name.rsplit("/", 1)[-1],
    )


@login_required
def chatbot(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    fresh_mode = request.GET.get("fresh") == "1"
    saved_resume_name = profile.resume.name.rsplit("/", 1)[-1] if profile.resume else ""

    if fresh_mode:
        initial = {
            "education": "",
            "field_of_study": "",
            "interests": "",
            "skills": "",
            "experience_years": 0,
            "career_goal": "",
        }
    else:
        initial = {
            "education": profile.education,
            "field_of_study": profile.field_of_study,
            "interests": profile.interests,
            "skills": profile.skills,
            "experience_years": profile.experience_years,
            "career_goal": profile.career_goal,
        }

    form_data = request.POST if request.method == "POST" and "assessment-submit" in request.POST else None
    file_data = request.FILES if form_data is not None else None
    form = AssessmentForm(form_data, file_data, initial=initial)

    if request.method == "POST" and "assessment-submit" in request.POST and form.is_valid():
        uploaded_resume = form.cleaned_data.get("resume")
        use_saved_resume = request.POST.get("use_saved_resume") == "on"
        resume_text = ""
        resume_name = ""
        try:
            if uploaded_resume:
                resume_text = extract_resume_text(uploaded_resume)
                resume_name = uploaded_resume.name
            elif use_saved_resume and profile.resume:
                with profile.resume.open("rb") as resume_file:
                    resume_text = extract_resume_text(resume_file)
                resume_name = saved_resume_name
        except ValidationError as error:
            form.add_error("resume", error)

        if not form.errors:
            data = form.cleaned_data
            extracted = extract_skills(resume_text) if resume_text else []
            user_skills = {
                skill.strip()
                for skill in f"{data['skills']},{','.join(extracted)}".split(",")
                if skill.strip()
            }
            cv_recs = rank_cv_careers(
                user_skills,
                data["field_of_study"],
                data["education"],
                data["experience_years"],
            )
            goal_recs = rank_goal_careers(
                data["career_goal"],
                data["interests"],
                user_skills,
                data["experience_years"],
            )
            cv_snapshots = serialize_recommendations(cv_recs)
            goal_snapshots = serialize_recommendations(goal_recs)
            score = readiness_score(user_skills, cv_recs or goal_recs)
            skills_chart = build_skills_chart(cv_snapshots, goal_snapshots)

            if uploaded_resume:
                profile.resume = uploaded_resume
                saved_resume_name = uploaded_resume.name
            profile.education = data["education"]
            profile.field_of_study = data["field_of_study"]
            profile.interests = data["interests"]
            profile.skills = ", ".join(sorted(user_skills, key=str.casefold))
            profile.experience_years = data["experience_years"]
            profile.career_goal = data["career_goal"]
            profile.save()

            assessment = Assessment.objects.create(
                user=request.user,
                education=data["education"],
                field_of_study=data["field_of_study"],
                interests=data["interests"],
                skills=", ".join(sorted(user_skills, key=str.casefold)),
                experience_years=data["experience_years"],
                career_goal=data["career_goal"],
                resume_name=resume_name,
                extracted_skills=extracted,
                recommendations=cv_snapshots,
                goal_recommendations=goal_snapshots,
                readiness_score=score,
            )
            return render(request, "chatbot.html", {
                "form": AssessmentForm(initial={
                    "education": data["education"],
                    "field_of_study": data["field_of_study"],
                    "interests": data["interests"],
                    "skills": profile.skills,
                    "experience_years": data["experience_years"],
                    "career_goal": data["career_goal"],
                }),
                "result": {
                    "assessment": assessment,
                    "recommendations": cv_snapshots,
                    "goal_recommendations": goal_snapshots,
                    "skills_chart": skills_chart,
                },
                "history": request.user.career_assessments.all()[:8],
                "chat_messages": request.session.get("career_chat", []),
                "fresh_mode": False,
                "saved_resume_name": saved_resume_name,
            })

    if request.method == "POST" and "chat-submit" in request.POST:
        message = request.POST.get("message", "").strip()
        if message:
            chat = request.session.get("career_chat", [])
            reply = assistant_reply(message[:1000], profile, chat_history=chat)
            chat.append({"sender": "you", "text": message[:1000]})
            chat.append({"sender": "assistant", "text": reply})
            request.session["career_chat"] = chat[-20:]
        return redirect("chatbot")

    return render(request, "chatbot.html", {
        "form": form,
        "history": request.user.career_assessments.all()[:8],
        "chat_messages": request.session.get("career_chat", []),
        "fresh_mode": fresh_mode,
        "saved_resume_name": saved_resume_name,
    })


@login_required
def assessment_detail_legacy(request, assessment_id):
    assessment = get_object_or_404(Assessment, pk=assessment_id, user=request.user)
    return redirect("assessment_detail", slug=assessment.slug)


@login_required
def assessment_detail(request, slug):
    assessment = get_object_or_404(Assessment, slug=slug, user=request.user)
    prev_assessment = (
        Assessment.objects
        .filter(user=request.user, created_at__lt=assessment.created_at)
        .order_by("-created_at")
        .first()
    )
    readiness_delta = (
        assessment.readiness_score - prev_assessment.readiness_score
        if prev_assessment else None
    )
    skills_chart = build_skills_chart(
        assessment.recommendations or [],
        assessment.goal_recommendations or [],
    )
    return render(request, "assessment_detail.html", {
        "assessment": assessment,
        "prev_assessment": prev_assessment,
        "readiness_delta": readiness_delta,
        "skills_chart": skills_chart,
    })


def _render_career_detail(request, career=None, occ=None):
    from .models import OccupationSkillRelation

    user_profile = UserProfile.objects.filter(user=request.user).first() if request.user.is_authenticated else None
    user_skills_lower = {
        s.strip().casefold()
        for s in (user_profile.skills if user_profile else "").split(",")
        if s.strip()
    }

    if occ is not None:
        essential = list(
            OccupationSkillRelation.objects
            .filter(occupation=occ, relation_type="essential")
            .values_list("skill__preferred_label", flat=True)[:30]
        )
        optional = list(
            OccupationSkillRelation.objects
            .filter(occupation=occ, relation_type="optional")
            .values_list("skill__preferred_label", flat=True)[:20]
        )
        alt_titles = [a.strip() for a in (occ.alt_labels or "").splitlines() if a.strip()][:10]
        matched_essential = [s for s in essential if s.casefold() in user_skills_lower]
        missing_essential = [s for s in essential if s.casefold() not in user_skills_lower]

        top_focus = ", ".join(missing_essential[:3] or essential[:3]) or "core domain skills"
        opt_focus = ", ".join(optional[:3]) or "complementary tools"
        roadmap = [
            {
                "title": "Master Essential Core Skills",
                "detail": f"Prioritize essential ESCO competencies for {occ.preferred_label}: {top_focus}.",
            },
            {
                "title": "Build Practical Portfolio Projects",
                "detail": f"Apply your skills in 1-2 measurable projects aligned with {occ.preferred_label} workflows.",
            },
            {
                "title": "Expand with Optional Skills",
                "detail": f"Strengthen your profile by adding complementary skills such as {opt_focus}.",
            },
            {
                "title": "Interview & Assessment Check",
                "detail": "Re-run your CareerMind AI assessment to verify your Readiness Score and prepare role-specific STAR stories.",
            },
        ]

        from urllib.parse import quote_plus
        q_yt = quote_plus(f"{occ.preferred_label} full course tutorial")
        q_skills = quote_plus(f"{top_focus} tutorial")
        learning_links = [
            {
                "title": f"YouTube: {occ.preferred_label} Full Course Tutorials",
                "url": f"https://www.youtube.com/results?search_query={q_yt}",
            },
            {
                "title": f"YouTube: Master Key Skills ({top_focus})",
                "url": f"https://www.youtube.com/results?search_query={q_skills}",
            },
            {
                "title": f"freeCodeCamp & Industry Project Guides",
                "url": f"https://www.youtube.com/results?search_query={quote_plus(occ.preferred_label + ' project from scratch')}",
            },
        ]

        return render(request, "career-detail.html", {
            "is_esco": True,
            "title": occ.preferred_label,
            "domain": f"ISCO Group {occ.isco_group}" if occ.isco_group else "ESCO Occupation",
            "experience_level": f"Code {occ.code}" if occ.code else "ESCO v1.2.1",
            "demand": "ESCO Standard Role",
            "salary_range": "",
            "summary": occ.description or "Standardized occupation profile from the ESCO v1.2.1 taxonomy.",
            "alt_titles": alt_titles,
            "essential_skills": essential,
            "optional_skills": optional,
            "matched_essential": matched_essential,
            "missing_essential": missing_essential,
            "roadmap": roadmap,
            "learning_links": learning_links,
        })

    if career is None:
        raise Http404("Career not found.")

    essential = career.skills_list
    matched_essential = [s for s in essential if s.casefold() in user_skills_lower]
    missing_essential = [s for s in essential if s.casefold() not in user_skills_lower]
    return render(request, "career-detail.html", {
        "is_esco": False,
        "career": career,
        "title": career.title,
        "domain": career.domain,
        "experience_level": career.experience_level,
        "demand": career.demand,
        "salary_range": career.salary_range,
        "summary": career.summary,
        "alt_titles": [],
        "essential_skills": essential,
        "optional_skills": [],
        "matched_essential": matched_essential,
        "missing_essential": missing_essential,
        "roadmap": career.roadmap,
        "learning_links": career.learning_links,
    })


@login_required
def career_detail_slug(request, slug):
    career = Career.objects.filter(slug=slug, is_active=True).first()
    if career is not None:
        return _render_career_detail(request, career=career)
    occ = get_object_or_404(EscoOccupation, slug=slug, is_active=True)
    return _render_career_detail(request, occ=occ)


@login_required
def career_detail(request):
    slug = request.GET.get("career", "").strip()
    pk = request.GET.get("pk", "").strip()

    if slug:
        return redirect("career_detail_slug", slug=slug)
    if pk:
        occ = get_object_or_404(EscoOccupation, pk=pk, is_active=True)
        return redirect("career_detail_slug", slug=occ.slug)

    latest = request.user.career_assessments.first()
    if latest and latest.recommendations:
        top = latest.recommendations[0]
        if top.get("slug"):
            return redirect("career_detail_slug", slug=top["slug"])
        if top.get("career_id"):
            occ = EscoOccupation.objects.filter(pk=top["career_id"], is_active=True).first()
            if occ and occ.slug:
                return redirect("career_detail_slug", slug=occ.slug)

    first_career = Career.objects.filter(is_active=True).first()
    if first_career:
        return redirect("career_detail_slug", slug=first_career.slug)
    first_occ = EscoOccupation.objects.filter(is_active=True).first()
    if first_occ and first_occ.slug:
        return redirect("career_detail_slug", slug=first_occ.slug)
    raise Http404("Career not found.")


@login_required
@require_POST
def clear_chat(request):
    request.session.pop("career_chat", None)
    return redirect("chatbot")


ISCO_MAJOR_GROUPS = [
    ("1", "Managers"),
    ("2", "Professionals"),
    ("3", "Technicians & Associate Professionals"),
    ("4", "Clerical Support Workers"),
    ("5", "Service & Sales Workers"),
    ("6", "Skilled Agricultural, Forestry & Fishery"),
    ("7", "Craft & Related Trades Workers"),
    ("8", "Plant & Machine Operators"),
    ("9", "Elementary Occupations"),
    ("0", "Armed Forces Occupations"),
]


def explore_careers(request):
    q = request.GET.get("q", "").strip()
    group = request.GET.get("group", "").strip()

    qs = EscoOccupation.objects.filter(is_active=True)
    if q:
        qs = qs.filter(
            Q(preferred_label__icontains=q)
            | Q(alt_labels__icontains=q)
            | Q(description__icontains=q)
        )
    if group and group in {g[0] for g in ISCO_MAJOR_GROUPS}:
        qs = qs.filter(isco_group__startswith=group)

    paginator = Paginator(qs, 24)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "explore_careers.html", {
        "page_obj": page_obj,
        "total_count": paginator.count,
        "query": q,
        "selected_group": group,
        "isco_groups": ISCO_MAJOR_GROUPS,
    })


def skill_autocomplete(request):
    q = request.GET.get("q", "").strip()
    if len(q) < 2:
        return JsonResponse({"skills": []})
    starts = list(
        EscoSkill.objects
        .filter(preferred_label__istartswith=q)
        .values_list("preferred_label", flat=True)[:8]
    )
    contains = list(
        EscoSkill.objects
        .filter(preferred_label__icontains=q)
        .exclude(preferred_label__istartswith=q)
        .values_list("preferred_label", flat=True)[:8]
    )
    combined = list(dict.fromkeys(starts + contains))[:12]
    return JsonResponse({"skills": combined})


@login_required
@require_POST
def chat_api(request):
    """AJAX endpoint for instant Career Assistant replies without page reload."""
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    message = (request.POST.get("message") or "").strip()
    if not message:
        return JsonResponse({"error": "Message cannot be empty."}, status=400)
    chat = request.session.get("career_chat", [])
    reply = assistant_reply(message[:1000], profile, chat_history=chat)
    chat.append({"sender": "you", "text": message[:1000]})
    chat.append({"sender": "assistant", "text": reply})
    request.session["career_chat"] = chat[-20:]
    return JsonResponse({"reply": reply})


@login_required
@require_POST
def add_profile_skills_api(request):
    """Add selected skills from the What-If simulator directly to the user's profile."""
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    raw = request.POST.get("skills", "")
    new_skills = [s.strip() for s in raw.split(",") if s.strip()]
    if not new_skills:
        return JsonResponse({"error": "No skills provided."}, status=400)
    existing = [s.strip() for s in (profile.skills or "").split(",") if s.strip()]
    seen = {s.casefold() for s in existing}
    added = []
    for sk in new_skills:
        if sk.casefold() not in seen:
            existing.append(sk)
            seen.add(sk.casefold())
            added.append(sk)
    profile.skills = ", ".join(sorted(existing, key=str.casefold))
    profile.save(update_fields=["skills"])
    return JsonResponse({"added": added, "total_skills": len(existing)})


def career_compare_api(request):
    """Compare two ESCO occupations side-by-side (shared & unique essential skills)."""
    from .models import OccupationSkillRelation

    pk1 = request.GET.get("pk1")
    pk2 = request.GET.get("pk2")
    if not pk1 or not pk2:
        return JsonResponse({"error": "Select two careers to compare."}, status=400)
    occ1 = get_object_or_404(EscoOccupation, pk=pk1, is_active=True)
    occ2 = get_object_or_404(EscoOccupation, pk=pk2, is_active=True)

    s1 = list(
        OccupationSkillRelation.objects
        .filter(occupation=occ1, relation_type="essential")
        .values_list("skill__preferred_label", flat=True)[:25]
    )
    s2 = list(
        OccupationSkillRelation.objects
        .filter(occupation=occ2, relation_type="essential")
        .values_list("skill__preferred_label", flat=True)[:25]
    )
    set1 = {s.casefold(): s for s in s1}
    set2 = {s.casefold(): s for s in s2}
    shared = [set1[k] for k in set1 if k in set2]
    only1 = [set1[k] for k in set1 if k not in set2]
    only2 = [set2[k] for k in set2 if k not in set1]

    return JsonResponse({
        "career1": {"pk": occ1.pk, "slug": occ1.slug, "title": occ1.preferred_label, "isco": occ1.isco_group, "skills_count": len(s1), "unique_skills": only1[:12]},
        "career2": {"pk": occ2.pk, "slug": occ2.slug, "title": occ2.preferred_label, "isco": occ2.isco_group, "skills_count": len(s2), "unique_skills": only2[:12]},
        "shared_skills": shared[:12],
    })


def career_roadmap(request):
    """Interactive 10th / 12th / UG interest-wise career roadmap & guidance."""
    from .roadmap_data import ACADEMIC_STAGES, INTEREST_PATHWAYS, build_academic_career_pathway

    stage = request.GET.get("stage", "after_12th").strip()
    interest = request.GET.get("interest", "").strip()
    custom_goal = request.GET.get("q", "").strip()

    # Auto-detect interest from logged-in user's profile if not explicitly chosen
    if not interest and request.user.is_authenticated:
        prof = UserProfile.objects.filter(user=request.user).first()
        blob = f"{prof.interests} {prof.career_goal} {prof.field_of_study}".casefold() if prof else ""
        for key, data in INTEREST_PATHWAYS.items():
            if any(t in blob for t in data["survey_terms"]):
                interest = key
                break
    if not interest:
        interest = "technology"

    pathway = build_academic_career_pathway(stage=stage, interest_key=interest, custom_goal=custom_goal)
    interests_list = [
        {"key": k, "label": v["label"], "icon": v["icon"]}
        for k, v in INTEREST_PATHWAYS.items()
    ]
    return render(request, "career_roadmap.html", {
        "stages": ACADEMIC_STAGES,
        "interests_list": interests_list,
        "pathway": pathway,
    })


@login_required
def assessment_pdf(request, slug):
    """Generate a theme-wise styled PDF report for a saved Assessment."""
    from io import BytesIO
    from django.template.loader import render_to_string
    from xhtml2pdf import pisa

    assessment = get_object_or_404(Assessment, slug=slug, user=request.user)
    skills_chart = build_skills_chart(
        assessment.recommendations or [],
        assessment.goal_recommendations or [],
    )
    html = render_to_string("assessment_pdf.html", {
        "assessment": assessment,
        "user": request.user,
        "skills_chart": skills_chart,
    })
    buffer = BytesIO()
    pdf_status = pisa.CreatePDF(html, dest=buffer, encoding="utf-8")
    if pdf_status.err:
        return HttpResponse("Could not generate PDF report.", status=500)

    response = HttpResponse(buffer.getvalue(), content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="CareerMind-Report-{assessment.slug}.pdf"'
    return response

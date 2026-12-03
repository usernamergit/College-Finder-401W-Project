from urllib.parse import urlencode

from django.shortcuts import render


JOB_TYPES = (
    ("full-time", "Full-time"),
    ("part-time", "Part-time"),
    ("contract", "Contract"),
    ("internship", "Internship"),
    ("temporary", "Temporary"),
)

WORKPLACE_TYPES = (
    ("remote", "Remote"),
    ("hybrid", "Hybrid"),
    ("onsite", "On-site"),
)

EXPERIENCE_LEVELS = (
    ("internship", "Internship"),
    ("entry-level", "Entry level"),
    ("mid-level", "Mid level"),
    ("senior", "Senior"),
)

JOB_SOURCES = (
    {
        "name": "Indeed",
        "description": "Search a broad mix of employers and industries.",
        "url": "https://www.indeed.com/jobs",
        "query_param": "q",
        "location_param": "l",
    },
    {
        "name": "LinkedIn",
        "description": "Explore roles and professional opportunities.",
        "url": "https://www.linkedin.com/jobs/search/",
        "query_param": "keywords",
        "location_param": "location",
    },
    {
        "name": "Google Jobs",
        "description": "Compare job results from across the web.",
        "url": "https://www.google.com/search",
        "query_param": "q",
        "location_param": None,
    },
    {
        "name": "ZipRecruiter",
        "description": "Browse opportunities from employers and recruiters.",
        "url": "https://www.ziprecruiter.com/jobs-search",
        "query_param": "search",
        "location_param": "location",
    },
    {
        "name": "USAJOBS",
        "description": "Find federal government jobs and internships.",
        "url": "https://www.usajobs.gov/Search/Results",
        "query_param": "search",
        "location_param": "l",
    },
    {
        "name": "HigherEdJobs",
        "description": "Discover faculty and staff roles in higher education.",
        "url": "https://www.higheredjobs.com/search/advanced_action.cfm",
        "query_param": "Keyword",
        "location_param": "Location",
    },
)


def _choice_value(request, parameter, choices):
    value = request.GET.get(parameter, "").strip().lower()
    return value if value in {choice[0] for choice in choices} else ""


def job_search(request):
    submitted = bool(request.GET)
    keywords = request.GET.get("q", "").strip()[:120]
    location = request.GET.get("location", "").strip()[:100]
    if not submitted and not location:
        location = "New England"

    job_type = _choice_value(request, "type", JOB_TYPES)
    workplace = _choice_value(request, "workplace", WORKPLACE_TYPES)
    experience = _choice_value(request, "experience", EXPERIENCE_LEVELS)
    minimum_salary = request.GET.get("salary", "").strip()
    if not minimum_salary.isdigit() or len(minimum_salary) > 6:
        minimum_salary = ""

    query_parts = [keywords]
    if job_type:
        query_parts.append(dict(JOB_TYPES)[job_type])
    if workplace:
        query_parts.append(dict(WORKPLACE_TYPES)[workplace])
    if experience:
        query_parts.append(dict(EXPERIENCE_LEVELS)[experience])
    if minimum_salary:
        query_parts.append("salary $" + minimum_salary + "+")
    search_query = " ".join(part for part in query_parts if part).strip()
    if not search_query:
        search_query = "jobs"

    search_location = location or ("Remote" if workplace == "remote" else "New England")
    sources = []
    for source in JOB_SOURCES:
        source_query = search_query
        if source["name"] == "Google Jobs":
            source_query += " jobs in " + search_location
        parameters = {source["query_param"]: source_query}
        if source["location_param"]:
            parameters[source["location_param"]] = search_location
        if source["name"] == "Google Jobs":
            parameters["ibp"] = "htl;jobs"
        sources.append(
            {
                **source,
                "search_url": source["url"] + "?" + urlencode(parameters),
            }
        )

    return render(
        request,
        "jobs/search.html",
        {
            "keywords": keywords,
            "location": location,
            "job_type": job_type,
            "workplace": workplace,
            "experience": experience,
            "minimum_salary": minimum_salary,
            "job_types": JOB_TYPES,
            "workplace_types": WORKPLACE_TYPES,
            "experience_levels": EXPERIENCE_LEVELS,
            "sources": sources,
            "search_query": search_query,
            "search_location": search_location,
        },
    )

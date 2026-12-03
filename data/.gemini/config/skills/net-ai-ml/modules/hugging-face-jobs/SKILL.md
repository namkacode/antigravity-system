---
name: hugging-face-jobs
description: "This skill should be used when users want to run any workload on Hugging Face Jobs infrastructure. Covers UV scripts, Docker-based jobs, hardware selection, cost estimation, authentication with tok..."
risk: safe
source: "https://github.com/huggingface/skills/tree/main/skills/hugging-face-jobs"
date_added: "2026-02-27"
---

# Running Workloads on Hugging Face Jobs

## Overview

Run any workload on fully managed Hugging Face infrastructure. No local setup required—jobs run on cloud CPUs, GPUs, or TPUs and can persist results to the Hugging Face Hub.

**Common use cases:**
- **Data Processing** - Transform, filter, or analyze large datasets
- **Batch Inference** - Run inference on thousands of samples
- **Experiments & Benchmarks** - Reproducible ML experiments
- **Model Training** - Fine-tune models (see `model-trainer` skill for TRL-specific training)
- **Synthetic Data Generation** - Generate datasets using LLMs
- **Development & Testing** - Test code without local GPU setup
- **Scheduled Jobs** - Automate recurring tasks

**For model training specifically:** See the `model-trainer` skill for TRL-based training workflows.


---

## Progressive Disclosure Reference Guide

> **Optimization Note (`agentskills.io` Progressive Disclosure):** The complete original specification (1030 lines, 100% preserved) has been moved to `references/detailed-guide.md` to prevent context dilution. Read only the specific line range needed below:

- **Running Workloads on Hugging Face Jobs** — `references/detailed-guide.md` (lines 1–2)
  - **Overview** — `references/detailed-guide.md` (lines 3–17)
  - **When to Use This Skill** — `references/detailed-guide.md` (lines 18–28)
  - **Key Directives** — `references/detailed-guide.md` (lines 29–40)
  - **Prerequisites Checklist** — `references/detailed-guide.md` (lines 41–67)
  - **Token Usage Guide** — `references/detailed-guide.md` (lines 68–156)
- **/// script** — `references/detailed-guide.md` (lines 157–157)
- **dependencies = ["huggingface-hub"]** — `references/detailed-guide.md` (lines 158–158)
- **///** — `references/detailed-guide.md` (lines 159–163)
- **Token is automatically available if passed via secrets** — `references/detailed-guide.md` (lines 164–166)
- **Use with Hub API** — `references/detailed-guide.md` (lines 167–169)
- **Or let huggingface_hub auto-detect** — `references/detailed-guide.md` (lines 170–229)
- **Example: Push results to Hub** — `references/detailed-guide.md` (lines 230–232)
- **/// script** — `references/detailed-guide.md` (lines 233–233)
- **dependencies = ["huggingface-hub", "datasets"]** — `references/detailed-guide.md` (lines 234–234)
- **///** — `references/detailed-guide.md` (lines 235–240)
- **Verify token is available** — `references/detailed-guide.md` (lines 241–243)
- **Use token for Hub operations** — `references/detailed-guide.md` (lines 244–246)
- **Create and push dataset** — `references/detailed-guide.md` (lines 247–259)
  - **Quick Start: Two Approaches** — `references/detailed-guide.md` (lines 260–269)
- **/// script** — `references/detailed-guide.md` (lines 270–270)
- **dependencies = ["transformers", "torch"]** — `references/detailed-guide.md` (lines 271–271)
- **///** — `references/detailed-guide.md` (lines 272–276)
- **Your workload here** — `references/detailed-guide.md` (lines 277–348)
- **❌ Will fail (remote container can't see your local path)** — `references/detailed-guide.md` (lines 349–355)
- **✅ Inline: read the local script file and pass its *contents*** — `references/detailed-guide.md` (lines 356–360)
- **✅ URL: host the script somewhere reachable** — `references/detailed-guide.md` (lines 361–363)
- **✅ URL from GitHub** — `references/detailed-guide.md` (lines 364–450)
- **Discover available UV script collections** — `references/detailed-guide.md` (lines 451–453)
- **Explore a specific collection** — `references/detailed-guide.md` (lines 454–459)
  - **Hardware Selection** — `references/detailed-guide.md` (lines 460–486)
  - **Critical: Saving Results** — `references/detailed-guide.md` (lines 487–497)
- **Push models** — `references/detailed-guide.md` (lines 498–500)
- **Push datasets** — `references/detailed-guide.md` (lines 501–503)
- **Push artifacts** — `references/detailed-guide.md` (lines 504–515)
- **Upload to S3, GCS, etc.** — `references/detailed-guide.md` (lines 516–524)
- **POST results to your API** — `references/detailed-guide.md` (lines 525–543)
- **Token automatically available from secrets** — `references/detailed-guide.md` (lines 544–546)
- **Push your results** — `references/detailed-guide.md` (lines 547–560)
  - **Timeout Management** — `references/detailed-guide.md` (lines 561–602)
  - **Cost Estimation** — `references/detailed-guide.md` (lines 603–634)
  - **Monitoring and Tracking** — `references/detailed-guide.md` (lines 635–640)
- **List all jobs** — `references/detailed-guide.md` (lines 641–643)
- **Inspect specific job** — `references/detailed-guide.md` (lines 644–646)
- **View logs** — `references/detailed-guide.md` (lines 647–649)
- **Cancel a job** — `references/detailed-guide.md` (lines 650–657)
- **List your jobs** — `references/detailed-guide.md` (lines 658–660)
- **List running jobs only** — `references/detailed-guide.md` (lines 661–663)
- **Inspect specific job** — `references/detailed-guide.md` (lines 664–666)
- **View logs** — `references/detailed-guide.md` (lines 667–670)
- **Cancel a job** — `references/detailed-guide.md` (lines 671–698)
- **Run multiple jobs** — `references/detailed-guide.md` (lines 699–701)
- **Wait for all to complete** — `references/detailed-guide.md` (lines 702–707)
  - **Scheduled Jobs** — `references/detailed-guide.md` (lines 708–713)
- **Schedule a UV script that runs every hour** — `references/detailed-guide.md` (lines 714–720)
- **Schedule with CRON syntax** — `references/detailed-guide.md` (lines 721–727)
- **Schedule a Docker-based job** — `references/detailed-guide.md` (lines 728–740)
- **Schedule a Docker job** — `references/detailed-guide.md` (lines 741–747)
- **Schedule a UV script** — `references/detailed-guide.md` (lines 748–750)
- **Schedule with GPU** — `references/detailed-guide.md` (lines 751–768)
- **MCP Tool** — `references/detailed-guide.md` (lines 769–786)
- **List all scheduled jobs** — `references/detailed-guide.md` (lines 787–789)
- **Inspect a scheduled job** — `references/detailed-guide.md` (lines 790–792)
- **Suspend (pause) a scheduled job** — `references/detailed-guide.md` (lines 793–795)
- **Resume a scheduled job** — `references/detailed-guide.md` (lines 796–798)
- **Delete a scheduled job** — `references/detailed-guide.md` (lines 799–802)
  - **Webhooks: Trigger Jobs on Events** — `references/detailed-guide.md` (lines 803–810)
- **Create webhook that triggers a job when a repo changes** — `references/detailed-guide.md` (lines 811–844)
  - **Common Workload Patterns** — `references/detailed-guide.md` (lines 845–924)
  - **Common Failure Modes** — `references/detailed-guide.md` (lines 925–954)
- **/// script** — `references/detailed-guide.md` (lines 955–955)
- **dependencies = ["package1", "package2>=1.0.0"]** — `references/detailed-guide.md` (lines 956–956)
- **///** — `references/detailed-guide.md` (lines 957–967)
  - **Troubleshooting** — `references/detailed-guide.md` (lines 968–978)
  - **Resources** — `references/detailed-guide.md` (lines 979–1005)
  - **Key Takeaways** — `references/detailed-guide.md` (lines 1006–1018)
  - **Quick Reference: MCP Tool vs CLI vs Python API** — `references/detailed-guide.md` (lines 1019–1030)

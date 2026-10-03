<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=venom&height=220&color=0:020617,40:001b2e,75:003b57,100:00d9ff&text=MAVERICK-VF142&fontColor=00E5FF&fontSize=55&fontAlignY=38&desc=OFFENSIVE%20SECURITY%20%E2%80%A2%20VULNERABILITY%20RESEARCH%20%E2%80%A2%20VAPT&descAlignY=60&descSize=16&animation=fadeIn"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=21&duration=2400&pause=700&color=00E5FF&center=true&vCenter=true&repeat=true&width=900&height=65&lines=%5B%2B%5D+Initializing+MAVERICK-VF142...;%5B%2B%5D+Target%3A+Web+%7C+API+%7C+Infrastructure;%5B%2B%5D+Mode%3A+Offensive+Security;%5B%2B%5D+Hunting+Broken+Trust+Boundaries...;%5B%E2%9C%93%5D+Access+Granted." alt="Typing SVG"/>

<br/>

<a href="https://ashutosh-jena.in">
<img src="https://img.shields.io/badge/PORTFOLIO-ashutosh--jena.in-00E5FF?style=for-the-badge&logo=firefoxbrowser&logoColor=000000"/>
</a>
<a href="https://linkedin.com/in/ashutosh-jena-865046246">
<img src="https://img.shields.io/badge/LINKEDIN-Ashutosh_Jena-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/>
</a>
<a href="https://profile.hackthebox.com/profile/019c5bc2-3916-728a-b388-372be8cd81a4">
<img src="https://img.shields.io/badge/HACKTHEBOX-MAVERICK0VF142-9FEF00?style=for-the-badge&logo=hackthebox&logoColor=000000"/>
</a>

<br/><br/>

<img src="https://komarev.com/ghpvc/?username=MAVERICK-VF142&label=TARGETS+OBSERVING&color=00d9ff&style=flat-square"/>

</div>

---

```console
┌──(visitor㉿github)-[~]
└─$ whoami

Ashutosh Jena
Security Researcher • Penetration Tester • Offensive Security Enthusiast

┌──(visitor㉿github)-[~]
└─$ cat mission.txt

Find what developers missed.
Understand why it failed.
Prove the impact.
Help secure it.
```

# `01 // OPERATOR PROFILE`

```yaml
operator:
  name: Ashutosh Jena
  codename: MAVERICK-VF142
  location: India 🇮🇳

specialization:
  primary:
    - Web Application Penetration Testing
    - API Security Testing
    - Vulnerability Research
    - Application Security

  secondary:
    - Mobile Application Security
    - Infrastructure Assessment
    - Security Engineering
    - Open Source Security Research

current_status:
  mode: "OFFENSIVE"
  focus: "Finding vulnerabilities that survive automated scanners."
  learning: "Advanced Web, API & Exploitation Techniques"

philosophy:
  - "Understand before exploiting."
  - "Impact matters more than scanner output."
  - "Authorization bugs are rarely just an IDOR."
```

---

# `02 // RESEARCH LOG`

<div align="center">

### ⚠️ PUBLICLY DISCLOSED SECURITY RESEARCH

</div>

| ID | Target | Vulnerability | Impact |
|:---|:---|:---|:---|
| **CVE-2026-83743** | Invoice Ninja | Broken Access Control / IDOR | Unauthorized resource access |
| **CVE-2026-83744** | Invoice Ninja | Server-Side Request Forgery | Server-side request abuse |
| **CVE-2026-82524** | UnoPIM | Unrestricted File Upload | **Remote Code Execution** |
| **GHSA-x397-5hrv-j9m9** | Cachet | Stored Cross-Site Scripting | Persistent client-side execution |

<div align="center">

[![CVE](https://img.shields.io/badge/CVE-2026--83743-FF1744?style=for-the-badge&logo=cve&logoColor=white)](https://nvd.nist.gov/vuln/detail/CVE-2026-83743)
[![CVE](https://img.shields.io/badge/CVE-2026--83744-FF1744?style=for-the-badge&logo=cve&logoColor=white)](https://nvd.nist.gov/vuln/detail/CVE-2026-83744)
[![CVE](https://img.shields.io/badge/CVE-2026--82524-FF1744?style=for-the-badge&logo=cve&logoColor=white)](https://nvd.nist.gov/vuln/detail/CVE-2026-82524)

</div>

```text
┌─────────────────────────────────────────────────────────────┐
│                    RESEARCH METHODOLOGY                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│   Recon ──► Map Trust ──► Attack ──► Verify ──► Impact     │
│                                       │                     │
│                                       ▼                     │
│                                  Reproduce                  │
│                                       │                     │
│                                       ▼                     │
│                                   Report                    │
│                                       │                     │
│                                       ▼                     │
│                                    Retest                   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

> **I don't collect vulnerabilities. I study why trust boundaries fail.**

📡 Research notes, technical write-ups and disclosures:  
**[ashutosh-jena.in](https://ashutosh-jena.in)**

---

# `03 // ATTACK SURFACE`

```text
                           ┌──────────────┐
                           │    TARGET    │
                           └──────┬───────┘
                                  │
                 ┌────────────────┼────────────────┐
                 │                │                │
                 ▼                ▼                ▼
          ┌────────────┐   ┌────────────┐   ┌────────────┐
          │  WEB APP   │   │    API     │   │   MOBILE   │
          └─────┬──────┘   └─────┬──────┘   └─────┬──────┘
                │                │                │
        ┌───────┼───────┐        │        ┌───────┼───────┐
        ▼       ▼       ▼        ▼        ▼       ▼       ▼
      AUTH    ACCESS   INPUT    BOLA    STORAGE  APIs    RE
              CONTROL           AUTH
        │       │       │        │        │       │       │
        └───────┴───────┴────────┴────────┴───────┴───────┘
                                  │
                                  ▼
                       ┌────────────────────┐
                       │    ATTACK PATH     │
                       └─────────┬──────────┘
                                 │
                                 ▼
                          IMPACT ANALYSIS
```

---

# `04 // VULNERABILITY CLASSES`

<table>
<tr>
<td width="50%" valign="top">

### 🌐 Web

```diff
+ Broken Access Control
+ Authentication Bypass
+ IDOR
+ SSRF
+ SQL Injection
+ Cross-Site Scripting
+ CSRF
+ SSTI
+ XXE
+ File Upload Attacks
+ Path Traversal
+ Command Injection
+ Business Logic Abuse
```

</td>
<td width="50%" valign="top">

### 🔌 API

```diff
+ BOLA
+ Broken Authentication
+ Object Property Authorization
+ Mass Assignment
+ JWT Weaknesses
+ Rate Limit Abuse
+ Excessive Data Exposure
+ API Enumeration
+ Business Logic Abuse
+ Improper Inventory Management
```

</td>
</tr>
</table>

---

# `05 // ARSENAL`

<div align="center">

### `WEB / API`

![Burp Suite](https://img.shields.io/badge/BURP_SUITE-FF6633?style=for-the-badge&logo=burpsuite&logoColor=white)
![Postman](https://img.shields.io/badge/POSTMAN-FF6C37?style=for-the-badge&logo=postman&logoColor=white)
![SQLmap](https://img.shields.io/badge/SQLMAP-B30000?style=for-the-badge)
![ffuf](https://img.shields.io/badge/FFUF-111827?style=for-the-badge)
![Gobuster](https://img.shields.io/badge/GOBUSTER-00ADD8?style=for-the-badge&logo=go&logoColor=white)

### `RECON / NETWORK`

![Nmap](https://img.shields.io/badge/NMAP-005F9E?style=for-the-badge)
![Wireshark](https://img.shields.io/badge/WIRESHARK-1679A7?style=for-the-badge&logo=wireshark&logoColor=white)
![tcpdump](https://img.shields.io/badge/TCPDUMP-111827?style=for-the-badge&logo=linux&logoColor=white)
![Netcat](https://img.shields.io/badge/NETCAT-00FF41?style=for-the-badge&logo=gnu-bash&logoColor=black)

### `EXPLOITATION`

![Metasploit](https://img.shields.io/badge/METASPLOIT-2596CD?style=for-the-badge)
![Hydra](https://img.shields.io/badge/HYDRA-8B4513?style=for-the-badge)
![Hashcat](https://img.shields.io/badge/HASHCAT-FF6600?style=for-the-badge)
![John](https://img.shields.io/badge/JOHN_THE_RIPPER-111111?style=for-the-badge)

### `ANDROID`

![ADB](https://img.shields.io/badge/ADB-3DDC84?style=for-the-badge&logo=android&logoColor=white)
![JADX](https://img.shields.io/badge/JADX-111827?style=for-the-badge&logo=android&logoColor=white)
![MobSF](https://img.shields.io/badge/MOBSF-00A98F?style=for-the-badge)
![APKTool](https://img.shields.io/badge/APKTOOL-3DDC84?style=for-the-badge&logo=android&logoColor=white)

### `ENVIRONMENT`

![Kali](https://img.shields.io/badge/KALI_LINUX-557C94?style=for-the-badge&logo=kalilinux&logoColor=white)
![Linux](https://img.shields.io/badge/LINUX-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Git](https://img.shields.io/badge/GIT-F05032?style=for-the-badge&logo=git&logoColor=white)
![Docker](https://img.shields.io/badge/DOCKER-2496ED?style=for-the-badge&logo=docker&logoColor=white)

</div>

---

# `06 // CURRENT OPERATION`

<div align="center">

## ⚡ EXPLOITLEDGER

### Pentest Engagement & Vulnerability Management Platform

[![Repository](https://img.shields.io/badge/VIEW_REPOSITORY-ExploitLedger-00E5FF?style=for-the-badge&logo=github&logoColor=black)](https://github.com/MAVERICK-VF142/ExploitLedger)

</div>

```text
┌──────────────────────────────── EXPLOITLEDGER ────────────────────────────────┐
│                                                                              │
│                             ┌────────────┐                                   │
│                             │ ENGAGEMENT │                                   │
│                             └─────┬──────┘                                   │
│                                   │                                          │
│          ┌────────────────────────┼──────────────────────────┐               │
│          │                        │                          │               │
│          ▼                        ▼                          ▼               │
│      ┌────────┐              ┌──────────┐               ┌────────┐           │
│      │ ASSETS │              │ COVERAGE │               │ TEAM   │           │
│      └───┬────┘              └────┬─────┘               └────────┘           │
│          │                        │                                          │
│          ▼                        ▼                                          │
│     ENDPOINT MAP          OWASP WSTG / API                                  │
│          │                        │                                          │
│          └───────────────┬────────┘                                          │
│                          ▼                                                   │
│                     ┌──────────┐                                             │
│                     │ FINDINGS │                                             │
│                     └────┬─────┘                                             │
│                          │                                                   │
│               ┌──────────┼───────────┐                                       │
│               ▼          ▼           ▼                                       │
│             CVSS       EVIDENCE    CWE                                      │
│               │          │           │                                       │
│               └──────────┼───────────┘                                       │
│                          ▼                                                   │
│                       RETEST                                                 │
│                          │                                                   │
│                          ▼                                                   │
│                       REPORT                                                 │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Built around the pentester workflow

`SCOPING` → `MAPPING` → `TESTING` → `FINDING` → `EVIDENCE` → `RETEST` → `REPORT`

**Core capabilities**

- Multi-tenant organizations
- Engagement management
- Asset & endpoint mapping
- OWASP WSTG methodology coverage
- OWASP API Security methodology
- CVSS & CWE tracking
- Evidence vault
- Retest workflows
- Developer remediation portal
- Client portal
- Security report generation
- AI-assisted finding workflows

---

# `07 // LAB NETWORK`

<div align="center">

<a href="https://profile.hackthebox.com/profile/019c5bc2-3916-728a-b388-372be8cd81a4">
<img src="https://www.hackthebox.com/badge/image/019c5bc2-3916-728a-b388-372be8cd81a4"/>
</a>

<br/><br/>

[![HTB](https://img.shields.io/badge/HACK_THE_BOX-OPERATIONS-9FEF00?style=for-the-badge&logo=hackthebox&logoColor=black)](https://profile.hackthebox.com/profile/019c5bc2-3916-728a-b388-372be8cd81a4)

[![THM](https://img.shields.io/badge/TRYHACKME-LABS-212C42?style=for-the-badge&logo=tryhackme&logoColor=white)](https://tryhackme.com/p/MAVERICKVF142)

</div>

---

# `08 // BUILD STACK`

I use development knowledge as an offensive-security advantage.

Understanding how software is built makes it easier to understand how it breaks.

<div align="center">

![Python](https://img.shields.io/badge/PYTHON-3776AB?style=flat-square&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JAVASCRIPT-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![TypeScript](https://img.shields.io/badge/TYPESCRIPT-3178C6?style=flat-square&logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/REACT-20232A?style=flat-square&logo=react&logoColor=61DAFB)
![FastAPI](https://img.shields.io/badge/FASTAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/POSTGRESQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/DOCKER-2496ED?style=flat-square&logo=docker&logoColor=white)
![Git](https://img.shields.io/badge/GIT-F05032?style=flat-square&logo=git&logoColor=white)

</div>

---

# `09 // GITHUB INTELLIGENCE`

<div align="center">

<img width="48%" src="https://github-readme-stats.vercel.app/api?username=MAVERICK-VF142&show_icons=true&theme=transparent&hide_border=true&title_color=00E5FF&icon_color=00E5FF&text_color=C9D1D9"/>

<img width="48%" src="https://github-readme-stats.vercel.app/api/top-langs/?username=MAVERICK-VF142&layout=compact&theme=transparent&hide_border=true&title_color=00E5FF&text_color=C9D1D9"/>

<br/>

<img width="70%" src="https://github-readme-streak-stats.herokuapp.com/?user=MAVERICK-VF142&theme=transparent&hide_border=true&stroke=00E5FF&ring=00E5FF&fire=00E5FF&currStreakLabel=00E5FF"/>

<br/><br/>

<img src="https://github-profile-trophy.vercel.app/?username=MAVERICK-VF142&theme=algolia&no-frame=true&no-bg=true&column=6&margin-w=10&margin-h=10"/>

</div>

---

# `10 // CREDENTIALS`

<details>

<summary><b>🏅 Expand security certifications & badges</b></summary>

<br/>

| Certification / Badge | Issuer |
|---|---|
| Introduction to Cybersecurity | IBM |
| Cybersecurity Tools & Cyber Attacks | IBM |
| Penetration Testing & Incident Response | IBM |
| Cyber Threat Intelligence | IBM |
| Network Security & Database Vulnerabilities | IBM |
| IT Fundamentals Specialization | IBM |

</details>

---

# `11 // COMMS`

<div align="center">

### `ESTABLISH CONNECTION`

<br/>

[![Website](https://img.shields.io/badge/WWW-ASHUTOSH--JENA.IN-00E5FF?style=for-the-badge&logo=firefoxbrowser&logoColor=000000)](https://ashutosh-jena.in)

[![LinkedIn](https://img.shields.io/badge/LINKEDIN-CONNECT-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/ashutosh-jena-865046246)

[![GitHub](https://img.shields.io/badge/GITHUB-MAVERICK--VF142-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/MAVERICK-VF142)

[![Email](https://img.shields.io/badge/EMAIL-OPEN_CHANNEL-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:ashutosh.jena.mav.1@gmail.com)

[![YouTube](https://img.shields.io/badge/YOUTUBE-SecureIT_Maverick-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://youtube.com/@secureit-maverick)

</div>

---

<div align="center">

```text
┌──(maverick㉿kali)-[~/research]
└─$ ./next_target.sh

[*] Enumerating attack surface...
[*] Questioning assumptions...
[*] Following the data...
[*] Breaking trust boundaries...
[+] Interesting behavior detected.

root@maverick:~# _
```

### `RECON → UNDERSTAND → EXPLOIT → PROVE → REMEDIATE`

<br/>

> ### **The quieter you become, the more you are able to hear.**

<br/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=14&duration=3500&pause=1000&color=00E5FF&center=true&vCenter=true&width=700&lines=Security+isn't+a+product.+It's+a+process.;Never+trust+the+client.;Authorization+is+a+backend+decision.;Every+assumption+is+an+attack+surface." />

<br/>

`[ EOF // MAVERICK-VF142 ]`

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&height=120&section=footer&color=0:00E5FF,40:003B57,75:001B2E,100:020617"/>

</div>

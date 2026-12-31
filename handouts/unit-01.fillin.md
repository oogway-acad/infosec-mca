# Unit 1: Introduction

## Session 1: Meaning of computer security, computer criminals (1.1, 1.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{vulnerability}} is a weakness that could be used to cause harm (the crack). A {{threat}} is a set of circumstances with the potential to cause loss or harm (the water). An {{attack}} is a threat carried out by exploiting a vulnerability. A {{control}} removes or reduces a vulnerability (the finger).

**2.** On the results portal, the admin password `admin123` is a {{vulnerability}}; a strong-password rule is a {{control}}.

**3.** C-I-A: assets are accessed only by authorized parties ({{confidentiality}}), changed only by authorized parties in authorized ways ({{integrity}}), and accessible to authorized parties when needed ({{availability}}).

**4.** Principle of {{easiest penetration}}: an intruder must be expected to use {{any}} available means of penetration. Complete the example.

| Way in | Effort (hours) |
|---------------------------|--------|
| Guess a staff password | 2 |
| Sniff the hostel Wi-Fi | 3 |
| Phish a staff member | 4 |
| Exploit the unpatched web server | 6 |
| Walk into the server room | 8 |
| **Attacker's choice** | {{password, 2}} |

**5.** MOM: an attack needs {{method}} (skills, tools), {{opportunity}} (time and access) and {{motive}} (a reason). At Colonial Pipeline the opportunity was {{an unused VPN account}} without two-factor login; the attackers were {{career criminals}}.

**6.** Why is removing the opportunity usually easier for a defender than removing the motive?

::: answer 3
The motive is in the attacker's mind (money, anger, politics), so the defender cannot control it. The opportunity depends on the defender's own system: access rights, unused accounts, monitoring. The defender can change those directly.
:::

## Session 2: Methods of defense, elements of security (1.3, 1.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** The five methods of defense: prevent, {{deter}}, {{deflect}}, {{detect}}, {{recover}}. A honeypot is an example of {{deflect}}; a "CCTV in use" sign is an example of {{deter}}.

**2.** The five kinds of control: {{encryption}}, software, {{hardware}}, policies and procedures, {{physical}}.

**3.** Complete what the weakest-link page showed.

| Controls on | Easiest path | Minimum effort (hours) |
|---------------------------|-------------|--------|
| None | password | 2 |
| HTTPS only | {{password}} | {{2}} |
| HTTPS + strong passwords | {{phishing}} | {{4}} |
| All six effort controls | {{phishing}} | {{26}} |
| All but two-factor login | {{phishing}} | {{10}} |

**4.** Alerts and an offline backup add {{0}} hours, because they {{detect}} and {{recover}} after the attack.

**5.** Four conditions for effective controls: awareness of the problem, {{likelihood of use}}, {{overlapping controls}} (defense in depth), and {{periodic review}}.

**6.** The six components: hardware, software, {{data}}, {{people}}, procedures, networks. A hash {{detects}} a change; it does not {{prevent}} it.

**7.** Why does the stored fingerprint have to be kept where the attacker cannot change it?

::: answer 3
Otherwise the attacker changes the marks and simply computes a new fingerprint for the changed record. The new fingerprint would match, so the change would not be detected.
:::

## Session 3: Threats, information vs network security (1.5, 1.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Complete the four classes of threat.

| Class | Meaning | Goal broken |
|--------------|----------------------------------------------|----------------------------|
| Interception | unauthorized party gains access | {{confidentiality}} |
| {{Interruption}} | asset lost, unavailable or unusable | availability |
| Modification | unauthorized party {{changes}} it | {{integrity}} |
| Fabrication | unauthorized party {{creates false objects}} | integrity ({{authenticity}}) |

**2.** WannaCry encrypting files: {{interruption}}. SolarWinds: {{modification}}, then interception. A fake eSewa login page: {{fabrication}}. A botnet flooding a website: {{interruption}} (denial of service).

**3.** Real attacks {{chain}} classes, so classify each {{step}}.

**4.** {{Network security}} is one part of {{information security}}, which protects information in any form and state.

**5.** Shredding old salary sheets: {{information}} security only. HTTPS on the college website: {{network}} (and so information) security.

**6.** In the Pokhara cooperative case, why was it mainly an information-security failure?

::: answer 3
The network was not broken into from outside. The attack used a person who opened an attachment, a weak procedure (the backup in the same server) and a missing policy. A firewall would not have stopped an email the staff member chose to open.
:::

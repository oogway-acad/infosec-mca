# Unit 1: Introduction — Summary

## Big ideas

- **Computer security** protects a system's assets so they keep **confidentiality, integrity and availability** (C-I-A).
- A **threat** becomes an **attack** only when someone exploits a **vulnerability**; a **control** reduces the vulnerability.
- **Easiest penetration:** the attacker uses any available way in, so a system is only as strong as its weakest point. Fix the cheapest path first.
- Every attack needs **method, opportunity and motive**; defenders can most easily remove the opportunity.
- Every threat is **interception, interruption, modification or fabrication**. Network security is one part of information security.

## Key terms

| Term | Meaning |
|----------|------------------------------------|
| Vulnerability | A weakness that could be used to cause harm |
| Threat | Circumstances with the potential to cause loss or harm |
| Attack | A threat carried out by exploiting a vulnerability |
| Control | An action, device, procedure or technique that reduces a vulnerability |
| C-I-A triad | Confidentiality, integrity and availability |
| Easiest penetration | An intruder will use any available means of entry |
| MOM | Method, opportunity and motive, all needed for an attack |
| Methods of defense | Prevent, deter, deflect, detect, recover |
| Interception / interruption | Unauthorized access / asset lost, unavailable or unusable |
| Modification / fabrication | Unauthorized change / unauthorized creation of false objects |
| Ransomware / phishing | Malware that locks data for payment / a fake message that tricks a person |
| Information vs network security | Information in every form and state vs networks, devices and data in transit |

## Classifications at a glance

- **Criminals:** amateur (opportunity, small gain), cracker (challenge, fame), career criminal (money), terrorist or state actor (politics, spying), hacktivist (a cause), malicious insider (revenge, money).
- **Kinds of control:** encryption (HTTPS), software (lockout, antivirus, logs), hardware (token, firewall appliance), policies and procedures (training, daily backup), physical (lock, CCTV, off-site backup).
- **Effective controls:** awareness of the problem, likelihood of use, overlapping controls (defense in depth), periodic review.
- **Six components:** hardware, software, data (Pfleeger), plus people, procedures, networks (Whitman and Mattord). **Adequate protection:** protect an item only while it has value (a question paper until the exam).
- **Class → goal:** interception → confidentiality; interruption → availability; modification → integrity; fabrication → integrity (authenticity).
- **Results-portal numbers:** efforts 2, 3, 4, 6, 8 → minimum 2 (password). All six controls → 26 (phishing, 4 + 16 + 6); without two-factor login → 10 (4 + 6).
- **Hash:** SHA-256 of "54/60" and "59/60" differ completely; a hash detects modification, it does not prevent it.

## Mistakes to avoid

- "The strongest firewall makes the system secure." The attacker moves to a weak password, a tricked employee or an unlocked room.
- "Attackers are outsiders with rare genius skills." Many use rented tools, insiders or stolen passwords.
- "Prevention is enough." Detect and recover too: offline backups save ransomware victims.
- "The hash protects the marks." It only detects, and only if the stored fingerprint is safe from the attacker.
- "One incident, one class." Real attacks chain classes; classify each step.
- "Network security and information security are the same." A secure network does not protect a laptop left in a taxi.

## Exam checklist

- I can define vulnerability, threat, attack and control, state easiest penetration, and expand MOM. *(2 marks)*
- I can name the class of threat and goal broken for an incident, and list the five methods of defense. *(2 marks)*
- I can explain C-I-A with banking examples, the five kinds of control, and compare an amateur with a career criminal using MOM. *(5 marks)*
- I can discuss methods, kinds and conditions for effective controls with the results-portal numbers, and analyze a case (Pokhara cooperative) with all the unit's vocabulary. *(10 marks)*

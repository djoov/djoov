<p>
<picture>
  <source media="(max-width: 640px)" srcset="assets/hero-mobile.svg" />
  <img src="assets/hero.svg" width="100%" alt="Nur Akhmad Van Jouvi. Curious about how systems work, and what makes them secure. Open to IT internships." />
</picture>
</p>

<p>
<a href="https://djooveazt.my.id"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg" /><img src="assets/btn-portfolio-light.svg" height="32" alt="Portfolio" /></picture></a>
<a href="https://djooveazt.my.id/cv/CV-Nur-Akhmad-Van-Jouvi-EN.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-cv-dark.svg" /><img src="assets/btn-cv-light.svg" height="32" alt="View CV" /></picture></a>
<a href="https://www.linkedin.com/in/vanjouvi"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg" /><img src="assets/btn-linkedin-light.svg" height="32" alt="LinkedIn" /></picture></a>
<a href="mailto:vanjouvi260@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg" /><img src="assets/btn-email-light.svg" height="32" alt="Email" /></picture></a>
</p>

Hi, I'm Jovi. I study Informatics Engineering at Perbanas Institute in Jakarta, and I'm looking for an **IT internship**, ideally in cybersecurity.

- **AI Research Intern** at Swiss German University, since August 2025
- **[eJPT](https://certs.ine.com/70b73719-8076-4131-9255-21d93f58a3bf)** (Junior Penetration Tester) from INE, December 2026
- **Co-founder** of [Syntax Genesis](https://discord.gg/43envQNhAQ), a free Indonesian-language tech community on Discord
- **Volunteer web developer** at [Yayasan Hidayah Dharma Nusantara](https://www.hidanus.or.id/)

## What I'm working on

### Watching AI traffic that is encrypted

<p>
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/traffic-mobile-dark.svg" />
  <source media="(max-width: 640px)" srcset="assets/traffic-mobile-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/traffic-dark.svg" />
  <img src="assets/traffic-light.svg" width="100%" alt="A client sends encrypted requests through a gateway to a local model. Right key: 200. Gateway without the key: 403. Altered payload: 400." />
</picture>
</p>

What can you still see when requests to an AI model are encrypted? In my own lab I send them through an HTTPS gateway and check what each log and packet capture still shows. For plain API calls I can already match all three records of one request. For model traffic, that part is not done yet.

[See the lab](https://github.com/djoov/API_Logging)

### Moving wallet keys off the server

<p>
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/keys-mobile-dark.svg" />
  <source media="(max-width: 640px)" srcset="assets/keys-mobile-light.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="assets/keys-dark.svg" />
  <img src="assets/keys-light.svg" width="100%" alt="Before, one server held every private key. Now each user holds their own key. Threat evaluation still in progress." />
</picture>
</p>

My thesis starts from DonasiKuy, a blockchain donation app whose server used to hold every user's wallet key. Now users sign each transaction in their own MetaMask, and I'm evaluating how the threats changed with STRIDE. It runs on the Sepolia test network, so no real money is involved.

<a href="https://donasikuy.com"><img src="assets/projects/donasikuy.webp" width="100%" alt="DonasiKuy home page, with a 3D fox and live block data from the Sepolia test network" /></a>

[Open donasikuy.com](https://donasikuy.com) | [Case study](https://djooveazt.my.id/projects/donasikuy)

## Projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://djooveazt.my.id/projects/korpus-osint"><img src="assets/projects/korpus.webp" width="100%" alt="Screenshot of Korpus" /></a>

**Korpus**<br />
An investigation workspace for public sources. Every answer points to the passage it came from, and Korpus says so when the evidence is not enough.

[Case study](https://djooveazt.my.id/projects/korpus-osint) | [Code](https://github.com/djoov/korpus-osint)

</td>
<td width="50%" valign="top">
<a href="https://djooveazt.my.id/projects/nakamotox"><img src="assets/projects/nakamotox.webp" width="100%" alt="Screenshot of NakamotoX" /></a>

**NakamotoX**<br />
Shows step by step how a cipher scrambles a message, down to single bits. It covers ChaCha20, the cipher at the top of this page. A team project.

[Case study](https://djooveazt.my.id/projects/nakamotox) | [Code](https://github.com/djoov/kripto_simulator)

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://djooveazt.my.id/projects/annur-motor"><img src="assets/projects/annur.webp" width="100%" alt="Screenshot of Annur Motor" /></a>

**Annur Motor**<br />
A point-of-sale and stock app in real use at a parts shop, plus a catalogue site for buyers.

[Case study](https://djooveazt.my.id/projects/annur-motor) | [Live site](https://annurmotor.vercel.app)

</td>
<td width="50%" valign="top">
<a href="https://djooveazt.my.id/projects/platform-yhdn"><img src="assets/projects/yayasan.webp" width="100%" alt="Screenshot of Yayasan Hidayah Dharma Nusantara" /></a>

**Yayasan Hidayah Dharma Nusantara**<br />
A foundation's website for information and donations, with a member portal and an admin dashboard.

[Case study](https://djooveazt.my.id/projects/platform-yhdn) | [Live site](https://www.hidanus.or.id/)

</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://djooveazt.my.id/projects/mini-ftp"><img src="assets/projects/miniftp.webp" width="100%" alt="Screenshot of Mini-FTP" /></a>

**Mini-FTP**<br />
A home-made file transfer server that logs every session and refuses attempts to read files outside its folder.

[Case study](https://djooveazt.my.id/projects/mini-ftp) | [Code](https://github.com/djoov/network_programming/tree/main/proyek_miniftp)

</td>
<td width="50%" valign="top">
<a href="https://djooveazt.my.id/projects/kantin-kampus"><img src="assets/projects/kantin.webp" width="100%" alt="Screenshot of Kantin Kampus" /></a>

**Kantin Kampus**<br />
A small app with a full release pipeline: automated tests, staging, approval for production, rollback, and backups tested through failure drills.

[Case study](https://djooveazt.my.id/projects/kantin-kampus) | [Code](https://github.com/djoov/sdi-final-kantin)

</td>
</tr>
</table>

Also in progress: [Mini SOC Home Lab](https://djooveazt.my.id/projects/mini-soc-home-lab), [EduSlot](https://djooveazt.my.id/projects/eduslot) and [Ngulik](https://github.com/djoov/ngulik). [See all projects](https://djooveazt.my.id/projects)

## Toolkit

- **Security:** Wazuh, Burp Suite, Wireshark, TShark, Kali Linux, CIS Benchmarks, STRIDE
- **Monitoring:** Zabbix, Nagios
- **Software:** Python, TypeScript, Next.js, React, FastAPI, Flask, Flutter, PostgreSQL, Docker, GitHub Actions
- **AI:** Ollama, RAG, pgvector
- **Web3:** Solidity, Truffle, Web3.py

## Activity

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/djoov/djoov/output/github-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/djoov/djoov/output/github-snake.svg" width="100%" alt="A snake eating my contribution grid" />
</picture>
</p>

Away from the terminal, I'm usually listening to .Feast or overthinking *One Piece* theories.

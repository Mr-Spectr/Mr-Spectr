[![Abhay Rawat — Software engineering, data and AI](./pipeline.svg)](https://mr-spectr.github.io/my-portfolio/)

<p align="center">
  <a href="https://mr-spectr.github.io/my-portfolio/">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/abhay-rawat-790b24288/">LinkedIn</a> ·
  <a href="mailto:workwithabhay3006@gmail.com">Email</a> ·
  <a href="https://github.com/Mr-Spectr?tab=repositories">Repositories</a>
</p>

I build Python tools that turn scattered records into searchable data. At Rivyn, I test how log analysis tools handle real files, from the first upload to the final PDF.

**Public GitHub activity** · [Updates every 15 minutes](https://github.com/Mr-Spectr/Mr-Spectr/actions/workflows/activity.yml)

![Public commits, pull requests opened, issues filed and Kaggle rank](./highlights.svg)

## Selected projects

### [Multi-source search pipeline](https://github.com/Mr-Spectr/Multi-Source-Data-Intelligence-Search-Pipeline)

I built a single search API for web pages, REST responses, PDFs, CSVs and JSON files. The pipeline normalizes records and removes duplicates before indexing them, so users can search across sources in one query.

`Python` `FastAPI` `Docker` · [Implementation and CI · `2e10545`](https://github.com/Mr-Spectr/Multi-Source-Data-Intelligence-Search-Pipeline/commit/2e105450f63bac539d112a7a4aef986c7c592540)

### [Heavy equipment price prediction](https://github.com/Mr-Spectr/heavy-equipment-selling-price-prediction)

I used auction history, machine specifications and usage data to estimate resale prices. My model ranked **441st out of 2,593** on Kaggle’s public leaderboard, with a root mean squared logarithmic error of **0.19450**.

`Python` `LightGBM` · [Modeling notebook · `7b1a34b`](https://github.com/Mr-Spectr/heavy-equipment-selling-price-prediction/commit/7b1a34b926f24651a4b24ce1de20a7b3c47bf1b7)

### [Enterprise Knowledge Agent](https://github.com/Mr-Spectr/Enterprise-Knowledge-Agent-AgenticAI-)

My academic pilot explores how students and faculty can ask questions about Moodle records in plain language. The design checks the caller’s role before retrieving evidence for an answer about grades, attendance or courses.

`Retrieval-augmented generation` `Role-based access control`

## Engineering contributions

### Rivyn · Log analysis and testing

| Merged change | What I changed | Commit |
| :--- | :--- | :--- |
| PR #203 | Cleared the previous file selection after an unsupported drop so users wouldn’t accidentally upload the wrong file. | `189f098` |
| PR #205 | Fixed preview counts for LF, CRLF and CR line endings, including files with no final newline. | `d8584eb` |

**Bugs I reproduced and reported**

- **#243 · False alarms in log summaries.** I traced hardware error and process crash warnings back to routine Linux startup messages marked `INFO`.
- **#244 · PDF readability.** I reproduced faint severity labels in exported reports when the browser omitted background colors during printing.

Rivyn references are listed by number because the repository is currently unavailable to public visitors.

[Browse my public commits](https://github.com/search?q=author%3AMr-Spectr&type=commits) · [Pull requests](https://github.com/pulls?q=is%3Apr+author%3AMr-Spectr) · [Issues I opened](https://github.com/issues?q=is%3Aissue+author%3AMr-Spectr)

## More projects

- [REST API to CSV](https://github.com/Mr-Spectr/etl-rest-pipeline) — Flatten nested JSON with pandas and test malformed responses with pytest.
- [MACRA](https://github.com/Mr-Spectr/MACRA) — Explore Indian equity portfolios by investment amount, time horizon and risk preference in Streamlit.
- [FlutChat](https://github.com/Mr-Spectr/FlutChat) — Android chat application built with Flutter and Firebase.
- [GameMania](https://github.com/Mr-Spectr/GameMania) — Mobile game built with Flutter and Dart.

## Education & credentials

**NMIT Bengaluru** · B.Tech in Information Science  
**IIT Madras** · BS in Data Science and Applications

[Credly badges](https://www.credly.com/users/abhay-rawat.d65578c3/badges/credly) · [Google Skills profile](https://www.skills.google/public_profiles/08f5ad17-6599-4ca1-8942-eaf7a7f974c8)

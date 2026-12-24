# French lottery odds
1. Create a public GitHub repository with a `main` branch.
2. Settings > Pages > Source: **GitHub Actions**. Settings > Actions > General > Workflow permissions: **Read and write**.
3. Upload all these files, keeping the folders. If `.github` is hidden on your computer, use Add file > Create new file, name it `.github/workflows/update.yml` and paste the content.
4. Actions tab > Update draws and publish > Run workflow. Open the log of the fetch step: each game should show a number of downloaded draws.
5. Your link is shown in Settings > Pages.

Data comes from an undocumented FDJ service and can stop working. 18+. Not affiliated with FDJ.

## Italian draws
`scripts/italy.py` downloads Lotto and 10eLotto (lottoscientifico.com) and SuperEnalotto, MillionDay and EuroJackpot (estrazioni.it). Check both sites' terms before publishing their data. Lotto keeps the last 300 draw dates, all wheels pooled. VinciCasa, Win for Life, Super Win for Life and SiVinceTutto need manual import.

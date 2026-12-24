# NOAA Storm Events: skip the B for billions and most of 2023's damage disappears

- **Dataset:** Storm Events Database, bulk CSV files (`noaa-storm-events`)
- **Publisher:** NOAA National Centers for Environmental Information (NCEI), from National Weather Service reports (https://www.ncei.noaa.gov/stormevents/)
- **Domain:** weather and disasters
- **Cited notes:** 8 (8 tried on the real file)
- **Canonical URL:** https://kickstand.fyi/datasets/noaa-storm-events/

## Direct answer

Take only the newest details file for each year and convert damage endings K, M and B to thousands, millions and billions. The format guide shows only K and M; code that stops there gives $7.1 billion of property damage for 2023 instead of $16.6 billion, because two rows end in B. Do not use the 2024 file for national heat deaths: it has no heat entries from the Phoenix office after June, and the Weather Service prints 529 heat deaths against 250 in the file.

## Get the right file

Open the csvfiles directory and take StormEvents_details-ftp_v1.0_dYYYY_cYYYYMMDD.csv.gz, where d is the data year and c is the date the file was made. Several copies of the same year sit side by side: take only the one with the latest c date. The matching "fatalities" file has one row per person who died, and "locations" has one row per map point; neither is a list of events. All three link on EVENT_ID. Skip the legacy folder.

- **What went wrong when we tried:** All details files downloaded without a key. The documentation pages on the Storm Events website (FAQ, details and versions .jsp pages) returned an empty page that needs JavaScript, so the README and format PDF in the csvfiles directory were used instead. The Storm Prediction Center 2024 review page refused our tool (HTTP 403) and was not used.
- **Is it the latest?** Compare the c date in the file names. The README says the current year is updated monthly and earlier years can be corrected. The current year is incomplete: treat it as preliminary.
- **Tested edition:** Newest details file for each year 1950-2026 on the server on 2026-12-24 (creation dates vary by year; 2023 file created 2026-11-19)
- **One row is:** One row per event: one type of weather in one county, forecast zone or marine zone. A storm that crosses several areas has several rows that share an EPISODE_ID. (2,077,294 rows in the file we opened)
- **Reading it:** UTF-8, one header row, quoted text with line breaks inside narratives. Read everything as text first. DAMAGE_PROPERTY and DAMAGE_CROPS are text with a K, M or B suffix, and may be blank. STATE_FIPS and CZ_FIPS have no leading zeros. The row count is for the newest file of every year combined.
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1950_c20260323.csv.gz (fetched 2026-12-24, sha256 1e35567c59a1d71795a307409f0a104c0056a8337a071adf97ef0e0d84849c54)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1951_c20260323.csv.gz (fetched 2026-12-24, sha256 1f9df3d6b869fb74283979da2c2ba5c5493b62efe949613296885a5ddc1169ee)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1952_c20260323.csv.gz (fetched 2026-12-24, sha256 b4ebf3d4f08f567947328b9ab2304fed00db66bf569ac7e11680c925eb174c17)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1953_c20260323.csv.gz (fetched 2026-12-24, sha256 5a16c6cffe429c6de758061888aab7a9867971b67134f3cede591888e802ba14)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1954_c20260323.csv.gz (fetched 2026-12-24, sha256 3c12953da8a2c312fa88163ef1a581ba2a529b9d5adc51e3389f28fa72eff5b5)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1955_c20260323.csv.gz (fetched 2026-12-24, sha256 c503aadb9ca02fe8f9de0fa67e91218b02b4b8489af4f95c7cdc40d34c72c9cc)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1956_c20260323.csv.gz (fetched 2026-12-24, sha256 7e174ff83e01db4e4aa6f3173b868b88e01fe86c661aab8f38f0d9dc7e7edcde)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1957_c20260323.csv.gz (fetched 2026-12-24, sha256 f01af90a3036c5679bff848ff053018ba8dbec70b6a56dc3a7931816eedbb621)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1958_c20260323.csv.gz (fetched 2026-12-24, sha256 08e693f192ba7d87236782cfc50cb2dd945bed79b4865a97087050784b2c3c27)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1959_c20260323.csv.gz (fetched 2026-12-24, sha256 16bcd5c858e9564d7740515ea692acb38e9e1843eea93389d19bad9bcfb0e437)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1960_c20260323.csv.gz (fetched 2026-12-24, sha256 bcc63be071e44180af443c8aea6cc6c5878639153d31298c8e3ff177fc78d949)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1961_c20260323.csv.gz (fetched 2026-12-24, sha256 8564329d167cee630df4b2b0b515f47b2cbf75038d021c26fb7d992cfa80215f)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1962_c20260323.csv.gz (fetched 2026-12-24, sha256 0d425dd3a7e9bc1dfd175410ca05b1b2cf6c9da2bd09a68cba14b42038b74a30)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1963_c20260323.csv.gz (fetched 2026-12-24, sha256 6645fae7499ff345c82f731a0d2b4bd52769f57454051e25aeb01c5f77a2deb1)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1964_c20260323.csv.gz (fetched 2026-12-24, sha256 cdf48993d5943d3671b00b60aba888d8cf30cb958420b932c558d98b46e1946f)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1965_c20260323.csv.gz (fetched 2026-12-24, sha256 d661fa8ce1c797d8c0889d9ffc8996824b2c63134d6dc72d3f74cb0b33ecf4f7)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1966_c20260323.csv.gz (fetched 2026-12-24, sha256 fa0ac0cb7966500f211128a686cbfb467ae38744984a0d71f90c427837e0561e)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1967_c20260323.csv.gz (fetched 2026-12-24, sha256 ac380744c276c2ce1faebd5581bdb5259046c6c0285674aa8660f51069d2f098)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1968_c20260323.csv.gz (fetched 2026-12-24, sha256 b904803e325886c01b2bd10e691fc195621f80ab1d555511a126f58b2dda727c)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1969_c20260323.csv.gz (fetched 2026-12-24, sha256 678a98911e5186aa457b68837fef43110b3b7c50dc3cd2ac18d81fa10b0ff5cc)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1970_c20260323.csv.gz (fetched 2026-12-24, sha256 644e9d4cd5fd76d106563e249665844c5b34be0dcccfec0810163b6c0db4a664)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1971_c20260323.csv.gz (fetched 2026-12-24, sha256 2ff40430087c225efb1fbbcb6b33e3a56deb3ed5bd4ec83f9161f68e2befc457)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1972_c20260323.csv.gz (fetched 2026-12-24, sha256 701e402581b90cb3e51bce4cd678fbe4615a0f38360205b55a8f660f6a1e5440)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1973_c20260323.csv.gz (fetched 2026-12-24, sha256 8ca0e3ff1215904604a94b3b29436815b72d53eb28b1b4482c3a7ea6537864ae)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1974_c20260323.csv.gz (fetched 2026-12-24, sha256 1101840c628a3c2d9a9f6e586b9b07456d0b93365fdcbeb84503cf096004fb8d)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1975_c20260323.csv.gz (fetched 2026-12-24, sha256 1d7832faa12ca0590f07fdf788059ac6ac907cf21e98fcaed28a420ce8c16d4a)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1976_c20260323.csv.gz (fetched 2026-12-24, sha256 cd0d8d4228d81201494e42114c9308baa06fb8137e7c9b6c9073c09b4e30384b)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1977_c20260323.csv.gz (fetched 2026-12-24, sha256 cd027905d5b0405374080a247377b11ddd6999859fe840c0b871c26635e38f15)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1978_c20260323.csv.gz (fetched 2026-12-24, sha256 1b2694a5c29fbceec8b0554deba5ddd7f229f3c4ff46eb31cfbcb586460c642b)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1979_c20260323.csv.gz (fetched 2026-12-24, sha256 e004e7908a30d73dfbfa67dbd0ef5f433dfa9d91bc10db962dd23dbec58d7646)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1980_c20260323.csv.gz (fetched 2026-12-24, sha256 8136c0350426e261e967169687567aa029a3061d996e3bdfa28df4ac491b7cd0)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1981_c20260323.csv.gz (fetched 2026-12-24, sha256 8321772333a97a516eac12cf7af911e5c566a909f7813318ceaa99fb3a4a3bb0)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1982_c20260323.csv.gz (fetched 2026-12-24, sha256 6625a14f26a43d874c6e00331eb05e2d02014eec1f090e791344476a90ffeb3a)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1983_c20260323.csv.gz (fetched 2026-12-24, sha256 46e5be14bcf238fc67e33f25033db311a3a66bdfbc2b6117bc30291f0f1bbd59)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1984_c20260527.csv.gz (fetched 2026-12-24, sha256 869d89d2d56e01a173ce5d26234f04ec153130169ac7efdc5fe8f3de52453f26)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1985_c20260323.csv.gz (fetched 2026-12-24, sha256 f8018eb135893a43f1708eea6f8a068e9d98d73bfaded5aaa5aa6f43a9aee058)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1986_c20260323.csv.gz (fetched 2026-12-24, sha256 b3e227369ed8e1a0e6a7b6eeb1ac55ea65ea69e9679b8615baa31a416ac2bf22)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1987_c20260323.csv.gz (fetched 2026-12-24, sha256 75841d0819d3b9f09e89db079fd5d3cd81e9643c642ea07fed4c3a7466d1b4b8)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1988_c20260323.csv.gz (fetched 2026-12-24, sha256 6f92f85c3af4d17210a94095b8b353def4c0bf9280e68f78d6380e202c4371c1)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1989_c20260323.csv.gz (fetched 2026-12-24, sha256 c506ea393bb292824aa8f7925cc07582120f7e5b80313be549c3e5b0d1a29386)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1990_c20260323.csv.gz (fetched 2026-12-24, sha256 c43695d31ffa32ba79f52b4d0a6ec53e2d69076058c2d91d91de4775fa449f87)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1991_c20260323.csv.gz (fetched 2026-12-24, sha256 cb46d6324a7f3fd3c3d6039a1350a3df0e005d731656c0657e88b715ff5d8f35)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1992_c20260323.csv.gz (fetched 2026-12-24, sha256 6cb5752c32c02ef8919476502f96e6014171c81460e34174ad5c91902d4d79b4)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1993_c20260323.csv.gz (fetched 2026-12-24, sha256 e5923d6d09a563117498824c3ca193ee6a6468f0dda57b6778dcd3c6fda36373)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1994_c20260323.csv.gz (fetched 2026-12-24, sha256 c20566eced304f6e5530ba945c7b91c152c0d83f349ebb3d0120b7e23be19b3d)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1995_c20260323.csv.gz (fetched 2026-12-24, sha256 acf39bac8c4c0a9631bbdee46b47a95b434d35bb78b779238d3b45f4d40618d5)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1996_c20260323.csv.gz (fetched 2026-12-24, sha256 518c43aadbffbf7509a2ab20cfa6b54f1d63f196b3d8aedb9ffd7d032968eb45)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1997_c20260323.csv.gz (fetched 2026-12-24, sha256 3fdcaa0a839d8b619161188d7d01b8e24e2688fcfc227ea15a73d7da876b36bc)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1998_c20260323.csv.gz (fetched 2026-12-24, sha256 21e4b8d8a88437a25f441ef453ab2ef96ef98f479f2d0f51d0f72b559176699b)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1999_c20260323.csv.gz (fetched 2026-12-24, sha256 c407d09273bc91d645f0f119bfd7128c153f1acb62c239f34572f483b09aacfb)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2000_c20260323.csv.gz (fetched 2026-12-24, sha256 a4ca5b02ad766bf50db2b192c127b625018f66bb9fb4d9746677d39ba2e392ab)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2001_c20260323.csv.gz (fetched 2026-12-24, sha256 77a84aa66aaa9f7f95a15ecb2d18451bc05be801ea10f606d2e83fb44f737e51)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2002_c20260323.csv.gz (fetched 2026-12-24, sha256 6f941b2ea120245e2e924093032c91c3377e7d1ea2c9163593456facb9ebe185)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2003_c20260323.csv.gz (fetched 2026-12-24, sha256 f6d23ba4043394a517c8c6b0db8346f940a1de3fb8cac76eee773c5797243e3c)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2004_c20260323.csv.gz (fetched 2026-12-24, sha256 b0827cd69b8d0ddc1446d8a322132502a05af19b1193c15eae118f13396844e3)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2005_c20260323.csv.gz (fetched 2026-12-24, sha256 d68e3cbfbe5fb79f720eccea372c53585614bab618f3c2a4433e47767f54e55f)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2006_c20261119.csv.gz (fetched 2026-12-24, sha256 54b52624b79bc29bc39888570f3cfdc7874f2f9d6fbe7740fe6cd34eea940827)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2007_c20261119.csv.gz (fetched 2026-12-24, sha256 a0b3d8e793554ffd93cf75715c9b035dc5a3d7021f436cc3ac272f13a82e4e0d)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2008_c20260323.csv.gz (fetched 2026-12-24, sha256 c97260e82760b17bc571d55e1ca1f5073ccc0558b774313d46dddc3e1ef39b37)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2009_c20261119.csv.gz (fetched 2026-12-24, sha256 88b3cfe2abe118b357e1ccb1921ffa131459d9366b476b851212756893e453c2)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2010_c20261119.csv.gz (fetched 2026-12-24, sha256 7877ae748a28b977d0a9c823417b617b5e2be4381d40973f7fa83650769c2fcd)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2011_c20261119.csv.gz (fetched 2026-12-24, sha256 4d6802bd04e04a8dad0474e601ea4de311c09504ce461bfab41fcbfa50c2c873)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2012_c20261119.csv.gz (fetched 2026-12-24, sha256 37758b9110746dac884c5c6a66353039874949ffd01f82de2f5b884b46164f5e)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2013_c20260323.csv.gz (fetched 2026-12-24, sha256 4fa4036ed1c7ea9a779d5a5841d18de08596c423920189a9e6173488d1a98260)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2014_c20260323.csv.gz (fetched 2026-12-24, sha256 410b457b1b9628cfd63292848a626482a88714c8bd8c45d56a0469f9de05d078)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2015_c20260323.csv.gz (fetched 2026-12-24, sha256 c4a5a24b8c69ad2b6b867790ce298f5b642a60516c9fce5550a8d2f67cd7bf2e)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2016_c20261119.csv.gz (fetched 2026-12-24, sha256 dfbc09a108a6b25e6bd70439521ad908337c6a93d8f0dd90f19bf9d233e38817)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2017_c20261119.csv.gz (fetched 2026-12-24, sha256 d52889d1a7c2d7ed735b8cd9822ea5799b7de1b16e3c32b2afdc32ecc0e8ff74)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2018_c20261119.csv.gz (fetched 2026-12-24, sha256 a78e6af4c2d1d611668ba91a184ada57bc0bd3198a85e7401ce483069105fca4)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2019_c20261119.csv.gz (fetched 2026-12-24, sha256 35ae6ee519ff19e057ada1f55e42e3e86a7faaeebee3e48390c82a36f639f939)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2020_c20261119.csv.gz (fetched 2026-12-24, sha256 7f154656d057a24e37fb4d67d1825b5ba6357387fa0b8057e0cc9e2335647738)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2021_c20261119.csv.gz (fetched 2026-12-24, sha256 152e89ea4fae613ebe7a572451fc147da4f996d4956118f6d5b9f5044d6b06c8)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2022_c20261119.csv.gz (fetched 2026-12-24, sha256 9dc456141499b46593c2598c05cf95bf4d4c19d24066368aacff61005bb2bdd1)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2023_c20261119.csv.gz (fetched 2026-12-24, sha256 731b7c9e73900a815f0352f65c469903976f1c971614963eb5cd37196d0b47a4)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2024_c20261119.csv.gz (fetched 2026-12-24, sha256 c8cd847ae2e0feaf6966b531e2d221cc0649f76393953ca3ba2d1443ff7a1cfb)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2025_c20261119.csv.gz (fetched 2026-12-24, sha256 dfa4627401446932774886035c4921f339ca74fe69d505bed319751553d739b9)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2026_c20261119.csv.gz (fetched 2026-12-24, sha256 dc9f5ada3c40a567a3035a01617c400135fbc4fa64ed79ab9f00aeff1169a237)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2023_c20260323.csv.gz (fetched 2026-12-24, sha256 713784bed40d9e5a95b1d6240a654f865f3ef97703713105c7b35437270da134)
- **File:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d2023_c20261118.csv.gz (fetched 2026-12-24, sha256 1eab8673bc640c11c17c34de95096a153039c739789fdcc69bb2fb00f79ebd66)

## Check your total

- Property damage, US, 2023, millions of dollars: 16,630.24 million dollars from the file; 16,628.79 published at https://www.weather.gov/media/hazstat/sum23.pdf. Within 0.5%. Our total is 0.01 percent higher. The National Weather Service table was generated 2024-12-05 and our file was made 2026-11-19, so later corrections are the likely reason; we did not trace the rows.
- Direct weather deaths, US, 2023: 1,056 deaths from the file; 1,050 published at https://www.weather.gov/media/hazstat/sum23.pdf. Does not match. Six more in our later file. Tornado deaths match exactly at 86. Later corrections are the likely reason; we did not trace the six.
- Direct weather deaths, US, 2024: 774 deaths from the file; 1,084 published at https://www.weather.gov/media/hazstat/sum24.pdf. Does not match. Do not use the bulk file for 2024 heat deaths. The National Weather Service prints 310 more deaths; 279 of the gap is heat (529 printed, 250 in the file). The file has no heat entries at all from the Phoenix forecast office after June 2024, although that office entered 318 heat rows with 323 direct deaths in July to December 2023. The Arizona gap is also 279 (436 printed, 157 in the file). Missing Phoenix entries are therefore the likely explanation, inferred from these counts; NOAA has not confirmed it. The other 31 deaths are not explained.

## Questions it can answer

- How many people were killed directly by weather in a year, by type of event? Newest details file for the year: sum DEATHS_DIRECT by EVENT_TYPE. Report DEATHS_INDIRECT separately.
- What did storms cost in reported property damage in my state? Details file: convert DAMAGE_PROPERTY using K=1,000, M=1,000,000, B=1,000,000,000, filter STATE, sum, and state how many rows were blank.
- What hail, thunderstorm wind, flash flood or tornado reports are there for my county since 1996? Details files 1996 onward: CZ_TYPE='C', STATE_FIPS and CZ_FIPS for the county, and the EVENT_TYPE wanted.

## What it cannot answer

- Have floods, heat waves or winter storms become more common since 1950? In these files only tornadoes, hail and thunderstorm wind appear before 1996. Use instead: NOAA climate records, such as nClimGrid or station data from NCEI
- What was the full economic cost of a hurricane? Damage here is an estimate entered by local forecast offices, split over many rows, and blank on many of them. Use instead: National Hurricane Center storm reports, or insured-loss and federal aid data
- How many heat deaths did my city really have? These are deaths known to the local forecast office, and entries can be missing: the bulk file has no Phoenix heat entries after June 2024. Use instead: Death-certificate data from CDC WONDER or the county medical examiner

## What we did not check

- Why the bulk files have no Phoenix heat entries after June 2024. The 2025 file has none after May 2025 either, so its heat deaths may also be low; we had no published 2025 total to compare.
- How complete reporting is by forecast office or over time.
- Crop damage was not checked against a published total.
- The false county matches use codes seen on county rows since 1996, not an official county list.
- We did not count joined-up tornadoes or compare with the Storm Prediction Center, whose page refused our tool.

## Worked scenario

- **Question:** How much property damage did storms cause in my state last year?
- **Easy mistake:** Convert only K and M and 2023 property damage is $7,130 million; including the two B rows it is $16,630 million.
- **What to do:** Convert K, M and B, and stop with an error if any other ending appears.

## Top caveats

### Damage ends in K, M or B, and the guide shows only K and M (`noaa-storm-events-02`)
- **What happens:** Convert only K and M and 2023 property damage is $7,130 million; including the two B rows it is $16,630 million.
- **What to do:** Convert K, M and B, and stop with an error if any other ending appears.
- **Source:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/Storm-Data-Bulk-csv-Format.pdf (publisher, retrieved 2026-12-24)

### The folder holds several full copies of the same year (`noaa-storm-events-01`)
- **What happens:** Load every 2023 details file and you get 226,779 events; the newest file alone has 75,593.
- **What to do:** For each data year keep only the file with the latest c date in its name; do not load every file that matches the year.
- **Source:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/README (publisher, retrieved 2026-12-24)

### A blank damage field is not zero damage (`noaa-storm-events-03`)
- **What happens:** Treat blanks as zero and 61,927 events in 2023 "caused no property damage"; only 44,097 were recorded as zero.
- **What to do:** Count blanks as unknown and report how many there are next to any damage total.
- **Source:** https://www.weather.gov/media/directives/010_pdfs/pd01016005curr.pdf (publisher, retrieved 2026-12-24)

### Direct and indirect deaths are separate columns (`noaa-storm-events-04`)
- **What happens:** Add both columns and 2023 has 1,463 deaths; direct deaths are 1,056, against 1,050 in the official summary.
- **What to do:** Use DEATHS_DIRECT when comparing with published totals, and show DEATHS_INDIRECT as a separate line.
- **Source:** https://www.weather.gov/media/directives/010_pdfs/pd01016005curr.pdf (publisher, retrieved 2026-12-24)

### Most event types were not recorded before 1996 (`noaa-storm-events-05`)
- **What happens:** Count all events and storms rose 137.2 percent from 1995 to 1996; for the three types present in both years the rise was 8.2 percent.
- **What to do:** Start any all-events trend in 1996 or later. For longer trends use one of the three older types alone.
- **Source:** https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/StormEvents_details-ftp_v1.0_d1950_c20260323.csv.gz (probe, retrieved 2026-12-24)

## Agent & analyst checklist

- Compare your total with the published one: Property damage, US, 2023, millions of dollars is 16,628.79 million dollars.
- Compare your total with the published one: Direct weather deaths, US, 2023 is 1,050 deaths.
- Convert K, M and B, and stop with an error if any other ending appears.
- For each data year keep only the file with the latest c date in its name; do not load every file that matches the year.
- Count blanks as unknown and report how many there are next to any damage total.
- Use DEATHS_DIRECT when comparing with published totals, and show DEATHS_INDIRECT as a separate line.
- Start any all-events trend in 1996 or later. For longer trends use one of the three older types alone.

## FAQs

**Q: Have floods, heat waves or winter storms become more common since 1950?**
A: In these files only tornadoes, hail and thunderstorm wind appear before 1996. Use instead: NOAA climate records, such as nClimGrid or station data from NCEI

**Q: What was the full economic cost of a hurricane?**
A: Damage here is an estimate entered by local forecast offices, split over many rows, and blank on many of them. Use instead: National Hurricane Center storm reports, or insured-loss and federal aid data

**Q: How many heat deaths did my city really have?**
A: These are deaths known to the local forecast office, and entries can be missing: the bulk file has no Phoenix heat entries after June 2024. Use instead: Death-certificate data from CDC WONDER or the county medical examiner

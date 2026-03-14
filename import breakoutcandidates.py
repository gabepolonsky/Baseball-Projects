 import pybaseball
>>> from pybaseball import batting_stats
>>> from pybaseball import statcast
>>> import pandas as pd
>>> #statcast data for specific period(2025 season)
>>> data_2025 = batting_stats(2025)
>>> #Get data for all players with 50+ plate appearences
>>> data_qual_50 = batting_stats(2025, qual=50)
>>> #calculating gap of luck, higher value = most unlucky/potential breakout]
>>> df = batting_stats(2025, qual=50)
>>> df['wOBA_gap'] = df['xwOBA'] - df['wOBA']
>>> df = batting_stats(2025, qual=50, maximum_age=26)
>>> #sort by largest xwOBA - wOBA gap
>>> print(df.columns.tolist())
['IDfg', 'Season', 'Name', 'Team', 'Age', 'G', 'AB', 'PA', 'H', '1B', '2B', '3B', 'HR', 'R', 'RBI', 'BB', 'IBB', 'SO', 'HBP', 'SF', 'SH', 'GDP', 'SB', 'CS', 'AVG', 'GB', 'FB', 'LD', 'IFFB', 'Pitches', 'Balls', 'Strikes', 'IFH', 'BU', 'BUH', 'BB%', 'K%', 'BB/K', 'OBP', 'SLG', 'OPS', 'ISO', 'BABIP', 'GB/FB', 'LD%', 'GB%', 'FB%', 'IFFB%', 'HR/FB', 'IFH%', 'BUH%', 'wOBA', 'wRAA', 'wRC', 'Bat', 'Fld', 'Rep', 'Pos', 'RAR', 'WAR', 'Dol', 'Spd', 'wRC+', 'WPA', '-WPA', '+WPA', 'RE24', 'REW', 'pLI', 'phLI', 'PH', 'WPA/LI', 'Clutch', 'FB% (Pitch)', 'FBv', 'SL%', 'SLv', 'CT%', 'CTv', 'CB%', 'CBv', 'CH%', 'CHv', 'SF%', 'SFv', 'KN%', 'KNv', 'XX%', 'PO%', 'wFB', 'wSL', 'wCT', 'wCB', 'wCH', 'wSF', 'wKN', 'wFB/C', 'wSL/C', 'wCT/C', 'wCB/C', 'wCH/C', 'wSF/C', 'wKN/C', 'O-Swing%', 'Z-Swing%', 'Swing%', 'O-Contact%', 'Z-Contact%', 'Contact%', 'Zone%', 'F-Strike%', 'SwStr%', 'BsR', 'FA% (sc)', 'FT% (sc)', 'FC% (sc)', 'FS% (sc)', 'FO% (sc)', 'SI% (sc)', 'SL% (sc)', 'CU% (sc)', 'KC% (sc)', 'EP% (sc)', 'CH% (sc)', 'SC% (sc)', 'KN% (sc)', 'UN% (sc)', 'vFA (sc)', 'vFT (sc)', 'vFC (sc)', 'vFS (sc)', 'vFO (sc)', 'vSI (sc)', 'vSL (sc)', 'vCU (sc)', 'vKC (sc)', 'vEP (sc)', 'vCH (sc)', 'vSC (sc)', 'vKN (sc)', 'FA-X (sc)', 'FT-X (sc)', 'FC-X (sc)', 'FS-X (sc)', 'FO-X (sc)', 'SI-X (sc)', 'SL-X (sc)', 'CU-X (sc)', 'KC-X (sc)', 'EP-X (sc)', 'CH-X (sc)', 'SC-X (sc)', 'KN-X (sc)', 'FA-Z (sc)', 'FT-Z (sc)', 'FC-Z (sc)', 'FS-Z (sc)', 'FO-Z (sc)', 'SI-Z (sc)', 'SL-Z (sc)', 'CU-Z (sc)', 'KC-Z (sc)', 'EP-Z (sc)', 'CH-Z (sc)', 'SC-Z (sc)', 'KN-Z (sc)', 'wFA (sc)', 'wFT (sc)', 'wFC (sc)', 'wFS (sc)', 'wFO (sc)', 'wSI (sc)', 'wSL (sc)', 'wCU (sc)', 'wKC (sc)', 'wEP (sc)', 'wCH (sc)', 'wSC (sc)', 'wKN (sc)', 'wFA/C (sc)', 'wFT/C (sc)', 'wFC/C (sc)', 'wFS/C (sc)', 'wFO/C (sc)', 'wSI/C (sc)', 'wSL/C (sc)', 'wCU/C (sc)', 'wKC/C (sc)', 'wEP/C (sc)', 'wCH/C (sc)', 'wSC/C (sc)', 'wKN/C (sc)', 'O-Swing% (sc)', 'Z-Swing% (sc)', 'Swing% (sc)', 'O-Contact% (sc)', 'Z-Contact% (sc)', 'Contact% (sc)', 'Zone% (sc)', 'Pace', 'Def', 'wSB', 'UBR', 'Age Rng', 'Off', 'Lg', 'wGDP', 'Pull%', 'Cent%', 'Oppo%', 'Soft%', 'Med%', 'Hard%', 'TTO%', 'CH% (pi)', 'CS% (pi)', 'CU% (pi)', 'FA% (pi)', 'FC% (pi)', 'FS% (pi)', 'KN% (pi)', 'SB% (pi)', 'SI% (pi)', 'SL% (pi)', 'XX% (pi)', 'vCH (pi)', 'vCS (pi)', 'vCU (pi)', 'vFA (pi)', 'vFC (pi)', 'vFS (pi)', 'vKN (pi)', 'vSB (pi)', 'vSI (pi)', 'vSL (pi)', 'vXX (pi)', 'CH-X (pi)', 'CS-X (pi)', 'CU-X (pi)', 'FA-X (pi)', 'FC-X (pi)', 'FS-X (pi)', 'KN-X (pi)', 'SB-X (pi)', 'SI-X (pi)', 'SL-X (pi)', 'XX-X (pi)', 'CH-Z (pi)', 'CS-Z (pi)', 'CU-Z (pi)', 'FA-Z (pi)', 'FC-Z (pi)', 'FS-Z (pi)', 'KN-Z (pi)', 'SB-Z (pi)', 'SI-Z (pi)', 'SL-Z (pi)', 'XX-Z (pi)', 'wCH (pi)', 'wCS (pi)', 'wCU (pi)', 'wFA (pi)', 'wFC (pi)', 'wFS (pi)', 'wKN (pi)', 'wSB (pi)', 'wSI (pi)', 'wSL (pi)', 'wXX (pi)', 'wCH/C (pi)', 'wCS/C (pi)', 'wCU/C (pi)', 'wFA/C (pi)', 'wFC/C (pi)', 'wFS/C (pi)', 'wKN/C (pi)', 'wSB/C (pi)', 'wSI/C (pi)', 'wSL/C (pi)', 'wXX/C (pi)', 'O-Swing% (pi)', 'Z-Swing% (pi)', 'Swing% (pi)', 'O-Contact% (pi)', 'Z-Contact% (pi)', 'Contact% (pi)', 'Zone% (pi)', 'Pace (pi)', 'FRM', 'AVG+', 'BB%+', 'K%+', 'OBP+', 'SLG+', 'ISO+', 'BABIP+', 'LD+%', 'GB%+', 'FB%+', 'HR/FB%+', 'Pull%+', 'Cent%+', 'Oppo%+', 'Soft%+', 'Med%+', 'Hard%+', 'EV', 'LA', 'Barrels', 'Barrel%', 'maxEV', 'HardHit', 'HardHit%', 'Events', 'CStr%', 'CSW%', 'xBA', 'xSLG', 'xwOBA', 'L-WAR']
>>> woba_cols = [c for c in df.columns if 'woba' in c.lower()]
... print(f"Available wOBA columns: {woba_cols}")
... 
Available wOBA columns: ['wOBA', 'xwOBA']
>>> df['wOBA_gap'] = df['xwOBA'] - df['wOBA']
>>> breakout_candidates = df.sort_values(by='wOBA_gap', ascending=False)
>>> print(breakout_candidates[['Name', 'Team', 'PA', 'wOBA', 'xwOBA', 'wOBA_gap\
']].head(25))
                Name   Team   PA   wOBA  xwOBA  wOBA_gap
200   Jac Caglianone    KCR  232  0.239  0.321     0.082
215     Luis Vazquez    BAL   53  0.201  0.279     0.078
220      Jacob Amaya    CHW   73  0.120  0.197     0.077
157  Alejandro Osuna    TEX  176  0.270  0.336     0.066
199  Anthony Seigler    MIL   73  0.239  0.305     0.066
207      Henry Davis    PIT  283  0.229  0.293     0.064
198     Jorbit Vivas    NYY   66  0.242  0.304     0.062
217        Jace Jung    DET   55  0.181  0.241     0.060
186    Jack Suwinski    PIT  178  0.250  0.308     0.058
219      MJ Melendez    KCR   65  0.151  0.208     0.057
183    Triston Casas    BOS  112  0.256  0.304     0.048
91     Maximo Acosta    MIA   61  0.302  0.349     0.047
1      Carter Jensen    KCR   69  0.403  0.447     0.044
131   Edouard Julien    MIN  208  0.286  0.329     0.043
19       Sal Stewart    CIN   58  0.355  0.398     0.043
216     Jacob Melton    HOU   78  0.198  0.240     0.042
191  Heston Kjerstad    BAL  167  0.248  0.290     0.042
192   Samuel Basallo    BAL  118  0.246  0.286     0.040
101  Luis Garcia Jr.    WSN  526  0.300  0.339     0.039
2          Juan Soto    NYM  715  0.390  0.429     0.039
160   Andres Gimenez    TOR  369  0.269  0.308     0.039
166   Darell Hernaiz    ATH  197  0.266  0.305     0.039
138      Will Wagner  - - -  149  0.280  0.318     0.038
120  Enmanuel Valdez    PIT  102  0.290  0.327     0.037
16          Ben Rice    NYY  530  0.358  0.394     0.036

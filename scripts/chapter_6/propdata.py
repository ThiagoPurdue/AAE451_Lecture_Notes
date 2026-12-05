"""Published propeller data used in Chapter 6, typed from the UIUC Propeller Data Site.

Source: J. B. Brandt, R. W. Deters, G. K. Ananda, O. D. Dantsker and M. S. Selig, UIUC
Propeller Database, Volume 1, University of Illinois at Urbana-Champaign,
https://m-selig.ae.illinois.edu/props/propDB.html (wind tunnel measurements; the tests are
described in Brandt and Selig, AIAA Paper 2011-1255). The file name of each block is the
name of the data file on that site; the last number of a name is the rotation speed of the
run in revolutions per minute. Nothing here is a value of an aircraft designed for the
course RFP.

DYNAMIC   name -> rows (J, C_T, C_P) of the runs near 6,000 rpm, low advance ratios first.
          One published row is not carried: these are 40 of the 41 rows of the two
          APC 11x8.5E files (the sixth row of the first file is left out), and the page
          says so.
STATIC    name -> (rpm, C_T0, C_P0, file): the static run, the row at the highest speed
STATIC_RUN  name -> rows (rpm, C_T0, C_P0) of the same static run at lower rotation speeds,
          with the row of STATIC last: how much the coefficients at rest change with the
          rotation speed
PEAK_ETA  name -> rows (rpm, highest efficiency of the published rows, its J, file) of the
          runs at lower rotation speeds; the runs near 6,000 rpm are the highest that the
          database has for this propeller
GEOMETRY  name -> rows (r/R, c/R, beta in degrees) of the measured blade
DIAMETER  name -> diameter in inches;  PITCH  name -> pitch in inches
"""

DYNAMIC = {
    "APC 11x8.5E": [
        # apce_11x8.5_pg0457_5999.txt
        (0.086, 0.1075, 0.0571), (0.109, 0.1084, 0.0563), (0.134, 0.1092, 0.0561), (0.153, 0.1080, 0.0561),
        (0.175, 0.1072, 0.0564), (0.219, 0.1048, 0.0568), (0.242, 0.1030, 0.0569),
        (0.264, 0.1012, 0.0569), (0.288, 0.0999, 0.0572), (0.307, 0.0985, 0.0574), (0.328, 0.0965, 0.0573),
        (0.348, 0.0952, 0.0575), (0.374, 0.0925, 0.0572), (0.395, 0.0904, 0.0571), (0.413, 0.0882, 0.0567),
        (0.434, 0.0861, 0.0566),
        # apce_11x8.5_pg0459_5999.txt
        (0.370, 0.0924, 0.0571), (0.392, 0.0904, 0.0570), (0.415, 0.0879, 0.0567), (0.438, 0.0857, 0.0565),
        (0.459, 0.0832, 0.0562), (0.480, 0.0805, 0.0556), (0.501, 0.0778, 0.0552), (0.521, 0.0750, 0.0546),
        (0.546, 0.0716, 0.0538), (0.569, 0.0677, 0.0526), (0.591, 0.0635, 0.0509), (0.615, 0.0584, 0.0486),
        (0.637, 0.0525, 0.0455), (0.659, 0.0470, 0.0424), (0.680, 0.0415, 0.0390), (0.701, 0.0366, 0.0361),
        (0.724, 0.0321, 0.0333), (0.744, 0.0282, 0.0307), (0.770, 0.0233, 0.0274), (0.787, 0.0198, 0.0249),
        (0.810, 0.0154, 0.0219), (0.833, 0.0115, 0.0191), (0.853, 0.0074, 0.0163), (0.874, 0.0039, 0.0136),
    ],
    "APC 11x5.5E": [
        # apce_11x5.5_kt0471_6002.txt
        (0.088, 0.0859, 0.0333), (0.111, 0.0846, 0.0336), (0.132, 0.0832, 0.0338), (0.154, 0.0815, 0.0342),
        (0.176, 0.0797, 0.0345), (0.199, 0.0773, 0.0346), (0.220, 0.0747, 0.0346), (0.242, 0.0708, 0.0342),
        (0.263, 0.0668, 0.0335), (0.284, 0.0621, 0.0324), (0.304, 0.0574, 0.0311), (0.327, 0.0520, 0.0294),
        (0.349, 0.0481, 0.0282), (0.372, 0.0433, 0.0265), (0.395, 0.0393, 0.0251), (0.419, 0.0354, 0.0235),
        (0.438, 0.0320, 0.0222),
        # apce_11x5.5_kt0472_6000.txt
        (0.369, 0.0434, 0.0264), (0.392, 0.0395, 0.0250), (0.415, 0.0355, 0.0235), (0.435, 0.0323, 0.0223),
        (0.462, 0.0279, 0.0204), (0.480, 0.0250, 0.0193), (0.506, 0.0209, 0.0176), (0.528, 0.0172, 0.0160),
        (0.549, 0.0136, 0.0143), (0.570, 0.0100, 0.0125), (0.592, 0.0060, 0.0106), (0.614, 0.0021, 0.0086),
        (0.637, -0.0020, 0.0064),
    ],
}

STATIC = {
    "APC 10x5E": (6708, 0.0994, 0.0379, 'apce_10x5_static_pg0819.txt'),
    "APC 10x7E": (6542, 0.1139, 0.0512, 'apce_10x7_static_pg0811.txt'),
    "APC 11x5.5E": (6473, 0.0903, 0.0323, 'apce_11x5.5_static_kt0467.txt'),
    "APC 11x8.5E": (6122, 0.1083, 0.0564, 'apce_11x8.5_static_jb0452.txt'),
    "APC 11x10E": (5711, 0.1075, 0.0818, 'apce_11x10_static_pg0460.txt'),
}

STATIC_RUN = {
    "APC 11x8.5E": [   # apce_11x8.5_static_jb0452.txt, five of its sixteen rows
        (1973, 0.0960, 0.0584), (3929, 0.1011, 0.0573), (5027, 0.1031, 0.0581), (5284, 0.1071, 0.0561),
        (6122, 0.1083, 0.0564),
    ],
}

PEAK_ETA = {
    "APC 11x8.5E": [
        (4003, 0.691, 0.624, 'apce_11x8.5_jb0453_4003.txt'),
        (5000, 0.714, 0.575, 'apce_11x8.5_pg0456_5000.txt'),
    ],
}

GEOMETRY = {
    "APC 11x8.5E": [   # apce_11x8.5_geom.txt
        (0.15, 0.127, 46.08), (0.20, 0.147, 51.71), (0.25, 0.164, 46.18), (0.30, 0.179, 40.31),
        (0.35, 0.188, 35.62), (0.40, 0.191, 31.77), (0.45, 0.190, 28.70), (0.50, 0.186, 26.19),
        (0.55, 0.177, 24.10), (0.60, 0.166, 22.37), (0.65, 0.153, 20.85), (0.70, 0.138, 19.52),
        (0.75, 0.123, 18.35), (0.80, 0.108, 17.33), (0.85, 0.093, 16.38), (0.90, 0.079, 15.32),
        (0.95, 0.060, 14.19), (1.00, 0.041, 13.06),
    ],
}

DIAMETER = {"APC 10x5E": 10.0, "APC 10x7E": 10.0, "APC 11x5.5E": 11.0, "APC 11x8.5E": 11.0, "APC 11x10E": 11.0}
PITCH = {"APC 10x5E": 5.0, "APC 10x7E": 7.0, "APC 11x5.5E": 5.5, "APC 11x8.5E": 8.5, "APC 11x10E": 10.0}

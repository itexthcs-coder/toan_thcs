import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang21_p1_b2_c10_hh9(self):
    def fmt_dec(d):
        return str(d).replace('.', ',')

    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        R = randint(9, 15)
        d = 2 * R
        tu, mau = random.choice([(7, 10), (3, 4), (4, 5), (2, 3)])
        v_cau_cm3 = (4.0 / 3.0) * math.pi * (R ** 3)
        v_nuoc_lit = v_cau_cm3 * tu / mau / 1000.0
        v_dung = Decimal(str(v_nuoc_lit)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

        v_cau_lit = Decimal(str(v_cau_cm3 / 1000.0)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        v_con_lai = Decimal(str(v_cau_cm3 * (mau - tu) / mau / 1000.0)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        v_sai1 = (v_dung + Decimal('0.5')).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        v_sai2 = (v_dung - Decimal('0.4')).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

        hinh_ve = ('''\\begin{center}
\\begin{tikzpicture}[x=0.62cm, y=0.62cm, line cap=round, line join=round]
\\definecolor{mybg}{HTML}{FFFFFF}
\\definecolor{mydark}{HTML}{323C42}
\\definecolor{myoutline}{HTML}{4A6373}
\\definecolor{mywaterlight}{HTML}{EAF5FB}
\\definecolor{mywatermid}{HTML}{CBE6F5}
\\definecolor{mywaterdeep}{HTML}{9AC7E0}
\\definecolor{mybaseTop}{HTML}{F0DEC0}
\\definecolor{mybaseSide}{HTML}{C9A576}
\\definecolor{mybaseSideDark}{HTML}{9F7D54}
\\definecolor{mybaseDark}{HTML}{6E5236}
\\definecolor{mysand}{HTML}{EFE0C2}
\\definecolor{mysandMid}{HTML}{DFC8A2}
\\definecolor{mysandDark}{HTML}{B89A6D}
\\definecolor{myplantBg}{HTML}{8EB897}
\\definecolor{myplantFg}{HTML}{739E4D}
\\definecolor{myplantLight}{HTML}{9EC26E}
\\definecolor{myplantDark}{HTML}{364D26}
\\definecolor{myfishBody}{HTML}{F79A3E}
\\definecolor{myfishLight}{HTML}{FCD088}
\\definecolor{myfishDark}{HTML}{D16224}
\\definecolor{myfishOutline}{HTML}{6E3416}

\\providecommand{\\drawGoldfish}[4]{
\\begin{scope}[shift={(#1,#2)}, scale=#3, rotate=#4]
\\fill[myfishBody!80!myfishLight] (-0.35,0.22) .. controls (-0.15,0.68) and (0.25,0.72) .. (0.35,0.52)
.. controls (0.22,0.38) and (0.20,0.28) .. (0.22,0.20) -- cycle;
\\draw[myfishOutline, line width=0.6pt] (-0.35,0.22) .. controls (-0.15,0.68) and (0.25,0.72) .. (0.35,0.52)
.. controls (0.22,0.38) and (0.20,0.28) .. (0.22,0.20);
\\draw[myfishDark, line width=0.35pt] (-0.18,0.28) .. controls (-0.05,0.50) and (0.08,0.58) .. (0.18,0.59);
\\draw[myfishDark, line width=0.35pt] (-0.02,0.26) .. controls (0.08,0.45) and (0.18,0.52) .. (0.28,0.53);
\\draw[myfishDark, line width=0.35pt] (0.12,0.24) .. controls (0.18,0.36) and (0.24,0.42) .. (0.31,0.44);

\\fill[myfishLight!70!myfishBody] (0.65,0.02) .. controls (0.95,0.25) and (1.28,0.62) .. (1.58,0.65)
.. controls (1.32,0.32) and (1.25,0.12) .. (1.18,0.00)
.. controls (1.30,-0.15) and (1.42,-0.32) .. (1.55,-0.55)
.. controls (1.20,-0.52) and (0.90,-0.25) .. (0.65,-0.08) -- cycle;
\\draw[myfishOutline, line width=0.6pt] (0.65,0.02) .. controls (0.95,0.25) and (1.28,0.62) .. (1.58,0.65)
.. controls (1.32,0.32) and (1.25,0.12) .. (1.18,0.00)
.. controls (1.30,-0.15) and (1.42,-0.32) .. (1.55,-0.55)
.. controls (1.20,-0.52) and (0.90,-0.25) .. (0.65,-0.08);
\\foreach \\ang in {0.50, 0.32, 0.15, -0.02, -0.18, -0.36} {
\\draw[myfishDark, line width=0.35pt, opacity=0.8] (0.72, -0.02) .. controls (1.0, \\ang*0.5) .. (1.35, \\ang);
}

\\fill[myfishBody!80!myfishLight] (0.15,-0.22) .. controls (0.28,-0.48) and (0.45,-0.52) .. (0.58,-0.42)
.. controls (0.48,-0.30) and (0.45,-0.20) .. (0.45,-0.15) -- cycle;
\\draw[myfishOutline, line width=0.6pt] (0.15,-0.22) .. controls (0.28,-0.48) and (0.45,-0.52) .. (0.58,-0.42)
.. controls (0.48,-0.30) and (0.45,-0.20) .. (0.45,-0.15);
\\draw[myfishDark, line width=0.35pt] (0.28,-0.24) -- (0.44,-0.44);
\\draw[myfishDark, line width=0.35pt] (0.37,-0.20) -- (0.52,-0.36);

\\fill[myfishBody!75!white] (-0.28,-0.18) .. controls (-0.18,-0.46) and (-0.02,-0.55) .. (0.12,-0.48)
.. controls (0.02,-0.35) and (-0.05,-0.25) .. (-0.08,-0.18) -- cycle;
\\draw[myfishOutline, line width=0.55pt] (-0.28,-0.18) .. controls (-0.18,-0.46) and (-0.02,-0.55) .. (0.12,-0.48)
.. controls (0.02,-0.35) and (-0.05,-0.25) .. (-0.08,-0.18);

\\shade[top color=myfishDark!60!myfishBody, middle color=myfishBody, bottom color=myfishLight]
(-0.82,-0.02) .. controls (-0.55,0.34) and (0.10,0.42) .. (0.68,0.04)
.. controls (0.72,0.00) and (0.72,-0.05) .. (0.68,-0.10)
.. controls (0.10,-0.42) and (-0.55,-0.34) .. (-0.82,-0.02) -- cycle;
\\draw[myfishOutline, line width=0.7pt]
(-0.82,-0.02) .. controls (-0.55,0.34) and (0.10,0.42) .. (0.68,0.04)
.. controls (0.72,0.00) and (0.72,-0.05) .. (0.68,-0.10)
.. controls (0.10,-0.42) and (-0.55,-0.34) .. (-0.82,-0.02) -- cycle;

\\draw[myfishOutline, line width=0.6pt] (-0.30,0.22) .. controls (-0.15,0.02) and (-0.20,-0.16) .. (-0.36,-0.24);
\\draw[myfishLight, line width=0.5pt, opacity=0.7] (-0.34,0.20) .. controls (-0.20,0.02) and (-0.24,-0.15) .. (-0.40,-0.22);

\\begin{scope}[myfishDark, line width=0.35pt, opacity=0.7]
\\foreach \\sx/\\sy in {-0.08/0.12, 0.08/0.14, 0.24/0.12, 0.40/0.06, -0.02/0.00, 0.14/0.01, 0.30/0.00, 0.46/-0.02, -0.08/-0.12, 0.08/-0.12, 0.24/-0.10, 0.40/-0.08} {
\\draw (\\sx,\\sy+0.05) arc[start angle=90, end angle=-90, radius=0.055];
}
\\end{scope}

\\fill[myfishBody!85!myfishLight] (-0.30,-0.05) .. controls (-0.12,-0.25) and (-0.02,-0.40) .. (0.15,-0.45)
.. controls (0.10,-0.28) and (0.00,-0.15) .. (-0.15,-0.04) -- cycle;
\\draw[myfishOutline, line width=0.6pt] (-0.30,-0.05) .. controls (-0.12,-0.25) and (-0.02,-0.40) .. (0.15,-0.45)
.. controls (0.10,-0.28) and (0.00,-0.15) .. (-0.15,-0.04);
\\draw[myfishDark, line width=0.35pt] (-0.20,-0.10) -- (0.04,-0.38);
\\draw[myfishDark, line width=0.35pt] (-0.15,-0.08) -- (0.10,-0.36);

\\fill[white] (-0.52,0.06) circle (0.085);
\\draw[myfishOutline, line width=0.5pt] (-0.52,0.06) circle (0.085);
\\fill[mydark] (-0.535,0.06) circle (0.052);
\\fill[white] (-0.55,0.08) circle (0.02);
\\draw[myfishOutline, line width=0.55pt] (-0.82,-0.02) .. controls (-0.76,-0.05) and (-0.72,-0.04) .. (-0.68,-0.02);
\\end{scope}
}

\\providecommand{\\drawLeaf}[6]{
\\begin{scope}[shift={(#1,#2)}, rotate=#3]
\\fill[#6] (0,0) .. controls (#4*0.3,#5) and (#4*0.7,#5*0.8) .. (#4,0)
.. controls (#4*0.7,-#5*0.8) and (#4*0.3,-#5) .. (0,0) -- cycle;
\\draw[myplantDark, line width=0.5pt] (0,0) .. controls (#4*0.3,#5) and (#4*0.7,#5*0.8) .. (#4,0)
.. controls (#4*0.7,-#5*0.8) and (#4*0.3,-#5) .. (0,0) -- cycle;
\\end{scope}
}

\\fill[mybg] (-4.4, -4.4) rectangle (4.4, 4.9);

\\begin{scope}
\\fill[mybaseDark, opacity=0.18] (0, -3.72) ellipse [x radius=2.66, y radius=0.45];
\\shade[top color=mybaseSide, bottom color=mybaseSideDark]
(-2.62, -3.02) -- (-2.62, -3.45)
arc[start angle=180, end angle=360, x radius=2.62, y radius=0.58]
-- (2.62, -3.02)
arc[start angle=360, end angle=180, x radius=2.62, y radius=0.58] -- cycle;
\\fill[mybaseTop] (0, -3.02) ellipse [x radius=2.62, y radius=0.58];
\\fill[mybaseSideDark, opacity=0.45] (0, -3.12) ellipse [x radius=1.95, y radius=0.35];
\\draw[mybaseDark, line width=0.6pt, opacity=0.45]
(-2.55, -3.22) arc[start angle=180, end angle=360, x radius=2.55, y radius=0.54];
\\draw[mybaseDark, line width=1.1pt] (0, -3.02) ellipse [x radius=2.62, y radius=0.58];
\\draw[mybaseDark, line width=1.1pt]
(-2.62, -3.02) -- (-2.62, -3.45)
arc[start angle=180, end angle=360, x radius=2.62, y radius=0.58]
-- (2.62, -3.02);
\\end{scope}

\\def\\bowlOuter{
(-2.22, 2.55)
.. controls (-3.20, 1.90) and (-3.65, 1.05) .. (-3.65, -0.05)
.. controls (-3.65, -2.05) and (-2.10, -3.38) .. (0, -3.38)
.. controls (2.10, -3.38) and (3.65, -2.05) .. (3.65, -0.05)
.. controls (3.65, 1.05) and (3.20, 1.90) .. (2.22, 2.55)
}

\\fill[mywaterlight!60!white] \\bowlOuter arc[start angle=0, end angle=180, x radius=2.22, y radius=0.45] -- cycle;

\\begin{scope}
\\clip \\bowlOuter -- (2.22, 3.1) -- (-2.22, 3.1) -- cycle;

\\shade[top color=mywatermid!45!white, bottom color=mywaterdeep!55!white]
(-3.9, 1.65) -- (3.9, 1.65) -- (3.9, -3.5) -- (-3.9, -3.5) -- cycle;

\\fill[mywaterdeep, opacity=0.35] (-3.8, 1.8) rectangle (-2.9, -3.5);
\\fill[mywaterdeep, opacity=0.38] (2.9, 1.8) rectangle (3.8, -3.5);

\\fill[mywatermid!70!white, opacity=0.75] (0, 1.72) ellipse [x radius=3.08, y radius=0.58];
\\draw[myoutline, line width=0.65pt, opacity=0.45] (0, 1.72) ellipse [x radius=3.08, y radius=0.58];
\\draw[myoutline, line width=0.75pt, opacity=0.65]
(-3.08, 1.62) .. controls (-1.8, 1.15) and (-0.5, 1.25) .. (0.6, 1.12)
.. controls (1.5, 1.00) and (2.2, 1.48) .. (3.08, 1.58);
\\draw[white, line width=1.1pt, opacity=0.6]
(-2.6, 1.78) .. controls (-1.8, 1.38) and (-0.6, 1.42) .. (0.3, 1.34);

\\shade[top color=mysand, middle color=mysandMid, bottom color=mysandDark]
(-2.65, -2.55) .. controls (-1.2, -2.62) and (1.2, -2.62) .. (2.65, -2.55)
-- (2.65, -3.50) -- (-2.65, -3.50) -- cycle;

\\draw[mysandDark, line width=0.65pt, opacity=0.7]
(-2.65, -2.55) .. controls (-1.2, -2.62) and (1.2, -2.62) .. (2.65, -2.55);

\\foreach \\x/\\y/\\w/\\h/\\c in {-1.82/-2.68/0.065/0.032/mysandDark, -1.45/-2.82/0.06/0.03/mybaseDark, -1.15/-2.65/0.075/0.038/mybaseSide, -0.82/-2.86/0.068/0.032/mysandDark, -0.45/-2.72/0.058/0.028/mybaseDark, -0.12/-2.92/0.085/0.04/mybaseSide, 0.25/-2.75/0.07/0.034/mysandDark, 0.62/-2.90/0.062/0.03/mybaseDark, 0.95/-2.66/0.078/0.036/mysandDark, 1.32/-2.84/0.068/0.032/mybaseSide, 1.68/-2.70/0.06/0.03/mybaseDark, -1.55/-2.98/0.055/0.026/mybaseDark, -0.98/-3.02/0.06/0.028/mysandDark, -0.58/-3.10/0.052/0.024/mybaseDark, 0.15/-3.12/0.06/0.028/mysandDark, 0.82/-3.08/0.055/0.025/mybaseDark, 1.25/-3.02/0.058/0.026/mybaseDark, -0.25/-2.64/0.05/0.022/mybaseSideDark, 0.48/-2.63/0.052/0.024/mybaseSideDark, 1.45/-2.62/0.048/0.022/mybaseSideDark} {
\\fill[\\c!80!white] (\\x, \\y) ellipse [x radius=\\w, y radius=\\h];
\\draw[mybaseDark, line width=0.28pt, opacity=0.55] (\\x, \\y) ellipse [x radius=\\w, y radius=\\h];
}

\\draw[mywaterdeep, line width=5.5pt, opacity=0.55]
(-2.6, -2.45) .. controls (-1.9, -3.28) and (-1.1, -3.30) .. (0, -3.30)
.. controls (1.1, -3.30) and (1.9, -3.28) .. (2.6, -2.45);

\\begin{scope}[opacity=0.65]
\\draw[myplantBg, line width=1.6pt] (-2.25, -2.72) .. controls (-2.55, -2.0) and (-2.65, -1.2) .. (-2.80, -0.45);
\\foreach \\px/\\py/\\ang in {-2.35/-2.35/135, -2.42/-2.00/140, -2.50/-1.65/138, -2.58/-1.30/132, -2.65/-0.98/128, -2.72/-0.68/122}
\\fill[myplantBg] (\\px,\\py) [rotate=\\ang] ellipse [x radius=0.28, y radius=0.06];
\\foreach \\px/\\py/\\ang in {-2.35/-2.35/40, -2.42/-2.00/42, -2.50/-1.65/45, -2.58/-1.30/48, -2.65/-0.98/52}
\\fill[myplantBg] (\\px,\\py) [rotate=\\ang] ellipse [x radius=0.26, y radius=0.055];

\\draw[myplantBg, line width=1.2pt] (-1.35, -2.68) .. controls (-1.45, -2.2) and (-1.42, -1.70) .. (-1.50, -1.28);
\\foreach \\px/\\py/\\ang in {-1.38/-2.35/125, -1.41/-2.02/128, -1.44/-1.68/130, -1.47/-1.40/120}
\\fill[myplantBg] (\\px,\\py) [rotate=\\ang] ellipse [x radius=0.22, y radius=0.05];
\\foreach \\px/\\py/\\ang in {-1.38/-2.35/48, -1.41/-2.02/52, -1.44/-1.68/50}
\\fill[myplantBg] (\\px,\\py) [rotate=\\ang] ellipse [x radius=0.20, y radius=0.045];

\\draw[myplantBg, line width=1.4pt] (1.05, -2.68) .. controls (1.15, -2.0) and (1.12, -1.35) .. (0.95, -0.75);
\\foreach \\px/\\py/\\ang in {1.08/-2.25/30, 1.11/-1.85/35, 1.10/-1.48/40, 1.05/-1.10/45, 0.99/-0.82/55}
\\fill[myplantBg] (\\px,\\py) [rotate=\\ang] ellipse [x radius=0.28, y radius=0.06];
\\foreach \\px/\\py/\\ang in {1.08/-2.25/135, 1.11/-1.85/132, 1.10/-1.48/128, 1.05/-1.10/122}
\\fill[myplantBg] (\\px,\\py) [rotate=\\ang] ellipse [x radius=0.25, y radius=0.055];
\\end{scope}

\\begin{scope}[shift={(-1.75, -2.72)}]
\\fill[myplantFg] (0,0) .. controls (-0.4,0.6) and (-0.25,1.2) .. (-0.65,1.85) .. controls (-0.25,1.4) and (-0.05,0.7) .. (0.05,0) -- cycle;
\\draw[myplantDark, line width=0.55pt] (0,0) .. controls (-0.4,0.6) and (-0.25,1.2) .. (-0.65,1.85) .. controls (-0.25,1.4) and (-0.05,0.7) .. (0.05,0);

\\fill[myplantLight] (0,0) .. controls (-0.1,0.5) and (0.2,0.9) .. (0.08,1.55) .. controls (0.3,1.0) and (0.2,0.45) .. (0.05,0) -- cycle;
\\draw[myplantDark, line width=0.55pt] (0,0) .. controls (-0.1,0.5) and (0.2,0.9) .. (0.08,1.55) .. controls (0.3,1.0) and (0.2,0.45) .. (0.05,0);

\\fill[myplantFg] (0,0) .. controls (-0.35,0.35) and (-0.45,0.8) .. (-0.40,1.25) .. controls (-0.20,0.85) and (-0.12,0.35) .. (0,0) -- cycle;
\\draw[myplantDark, line width=0.55pt] (0,0) .. controls (-0.35,0.35) and (-0.45,0.8) .. (-0.40,1.25) .. controls (-0.20,0.85) and (-0.12,0.35) .. (0,0);
\\end{scope}

\\begin{scope}[shift={(-0.75, -2.76)}]
\\fill[myplantFg] (0,0) .. controls (-0.2,0.3) and (-0.1,0.6) .. (-0.32,0.92) .. controls (-0.1,0.65) and (0.0,0.3) .. (0.03,0) -- cycle;
\\draw[myplantDark, line width=0.55pt] (0,0) .. controls (-0.2,0.3) and (-0.1,0.6) .. (-0.32,0.92) .. controls (-0.1,0.65) and (0.0,0.3) .. (0.03,0);

\\fill[myplantLight] (0,0) .. controls (0.1,0.35) and (0.05,0.65) .. (0.22,0.95) .. controls (0.25,0.6) and (0.15,0.3) .. (0.04,0) -- cycle;
\\draw[myplantDark, line width=0.55pt] (0,0) .. controls (0.1,0.35) and (0.05,0.65) .. (0.22,0.95) .. controls (0.25,0.6) and (0.15,0.3) .. (0.04,0);

\\fill[myplantFg] (0,0) .. controls (0.25,0.2) and (0.35,0.35) .. (0.48,0.48) .. controls (0.30,0.25) and (0.15,0.12) .. (0.04,0) -- cycle;
\\draw[myplantDark, line width=0.55pt] (0,0) .. controls (0.25,0.2) and (0.35,0.35) .. (0.48,0.48) .. controls (0.30,0.25) and (0.15,0.12) .. (0.04,0);
\\end{scope}

\\begin{scope}[shift={(0.55, -2.68)}]
\\fill[myplantFg] (0,0) .. controls (-0.1,0.45) and (-0.05,0.85) .. (-0.22,1.30) .. controls (0.0,0.85) and (0.05,0.45) .. (0.04,0) -- cycle;
\\draw[myplantDark, line width=0.55pt] (0,0) .. controls (-0.1,0.45) and (-0.05,0.85) .. (-0.22,1.30) .. controls (0.0,0.85) and (0.05,0.45) .. (0.04,0);

\\fill[myplantLight] (0,0) .. controls (0.15,0.4) and (0.15,0.95) .. (0.35,1.42) .. controls (0.32,0.9) and (0.18,0.4) .. (0.04,0) -- cycle;
\\draw[myplantDark, line width=0.55pt] (0,0) .. controls (0.15,0.4) and (0.15,0.95) .. (0.35,1.42) .. controls (0.32,0.9) and (0.18,0.4) .. (0.04,0);
\\end{scope}

\\draw[myplantDark, line width=1.1pt] (1.42, -2.80) .. controls (1.58, -1.9) and (1.82, -1.0) .. (1.80, -0.05);
\\drawLeaf{1.48}{-2.48}{145}{0.45}{0.11}{myplantFg}
\\drawLeaf{1.48}{-2.48}{25}{0.42}{0.10}{myplantLight}
\\drawLeaf{1.56}{-2.05}{140}{0.48}{0.11}{myplantLight}
\\drawLeaf{1.56}{-2.05}{30}{0.45}{0.10}{myplantFg}
\\drawLeaf{1.65}{-1.58}{138}{0.50}{0.11}{myplantFg}
\\drawLeaf{1.65}{-1.58}{32}{0.46}{0.10}{myplantLight}
\\drawLeaf{1.72}{-1.10}{135}{0.48}{0.11}{myplantLight}
\\drawLeaf{1.72}{-1.10}{38}{0.44}{0.10}{myplantFg}
\\drawLeaf{1.78}{-0.65}{130}{0.45}{0.10}{myplantFg}
\\drawLeaf{1.78}{-0.65}{45}{0.42}{0.10}{myplantLight}
\\drawLeaf{1.80}{-0.18}{92}{0.46}{0.12}{myplantLight}

\\draw[myplantDark, line width=1.1pt] (1.75, -2.70) .. controls (2.25, -1.7) and (2.65, -0.6) .. (2.68, 0.35);
\\drawLeaf{1.98}{-2.28}{135}{0.44}{0.10}{myplantFg}
\\drawLeaf{1.98}{-2.28}{25}{0.42}{0.10}{myplantLight}
\\drawLeaf{2.18}{-1.82}{132}{0.46}{0.10}{myplantLight}
\\drawLeaf{2.18}{-1.82}{30}{0.45}{0.10}{myplantFg}
\\drawLeaf{2.36}{-1.32}{130}{0.48}{0.10}{myplantFg}
\\drawLeaf{2.36}{-1.32}{32}{0.45}{0.10}{myplantLight}
\\drawLeaf{2.52}{-0.82}{128}{0.46}{0.10}{myplantLight}
\\drawLeaf{2.52}{-0.82}{35}{0.42}{0.10}{myplantFg}
\\drawLeaf{2.62}{-0.32}{125}{0.42}{0.09}{myplantFg}
\\drawLeaf{2.62}{-0.32}{40}{0.38}{0.09}{myplantLight}
\\drawLeaf{2.68}{0.22}{88}{0.45}{0.11}{myplantLight}

\\drawGoldfish{-0.95}{-0.98}{0.92}{-3}
\\drawGoldfish{0.78}{0.62}{0.88}{2}

\\foreach \\x/\\y/\\r in {-1.65/-0.55/0.055, -1.72/-0.30/0.07, -1.75/-0.05/0.06, -1.70/0.18/0.05} {
\\fill[white, opacity=0.45] (\\x, \\y) circle (\\r);
\\draw[myoutline, line width=0.55pt] (\\x, \\y) circle (\\r);
\\fill[white] (\\x - \\r*0.35, \\y + \\r*0.35) circle (\\r*0.25);
}
\\foreach \\x/\\y/\\r in {-0.22/1.15/0.068, -0.18/1.40/0.055, -0.15/1.62/0.065} {
\\fill[white, opacity=0.45] (\\x, \\y) circle (\\r);
\\draw[myoutline, line width=0.55pt] (\\x, \\y) circle (\\r);
\\fill[white] (\\x - \\r*0.35, \\y + \\r*0.35) circle (\\r*0.25);
}
\\foreach \\x/\\y/\\r in {2.10/0.35/0.04, 2.25/0.75/0.05, 2.85/0.95/0.045, 3.05/0.40/0.05, -1.15/0.40/0.035, -1.35/0.95/0.04, 1.55/-0.45/0.03, 0.25/-0.35/0.03} {
\\fill[white, opacity=0.65] (\\x, \\y) circle (\\r);
}

\\fill[white, opacity=0.68] (-2.95, 1.25) .. controls (-3.15, 0.8) and (-3.25, 0.3) .. (-3.18, -0.15)
.. controls (-3.02, -0.18) and (-2.85, -0.12) .. (-2.75, -0.02)
.. controls (-2.85, 0.45) and (-2.72, 0.88) .. (-2.45, 1.25)
.. controls (-2.60, 1.35) and (-2.80, 1.35) .. cycle;
\\fill[white, opacity=0.70] (-2.92, -0.60) ellipse [x radius=0.14, y radius=0.22];
\\fill[white, opacity=0.25] (2.95, 1.20) .. controls (3.25, 0.4) and (3.30, -0.8) .. (2.95, -1.80)
.. controls (3.08, -0.8) and (3.05, 0.3) .. (2.78, 1.15) -- cycle;
\\end{scope}

\\draw[myoutline, line width=1.4pt] \\bowlOuter;

\\draw[myoutline, line width=0.55pt, opacity=0.5]
(-2.12, 2.50)
.. controls (-3.08, 1.86) and (-3.50, 1.02) .. (-3.50, -0.05)
.. controls (-3.50, -1.96) and (-2.00, -3.24) .. (0, -3.24)
.. controls (2.00, -3.24) and (3.50, -1.96) .. (3.50, -0.05)
.. controls (3.50, 1.02) and (3.08, 1.86) .. (2.12, 2.50);

\\draw[myoutline, line width=1.4pt] (0, 2.55) ellipse [x radius=2.22, y radius=0.45];
\\draw[myoutline, line width=0.9pt, opacity=0.75] (0, 2.50) ellipse [x radius=2.12, y radius=0.40];

\\draw[mydark, dashed, line width=1.2pt, dash pattern=on 3.2pt off 3.2pt]
(-3.65, 0.55) -- (-3.65, 4.35);
\\draw[mydark, dashed, line width=1.2pt, dash pattern=on 3.2pt off 3.2pt]
(3.65, 0.55) -- (3.65, 4.35);

\\draw[stealth-stealth, mydark, line width=1.45pt]
(-3.62, 3.72) -- (3.62, 3.72);

\\node[font=\\sffamily\\bfseries, text=mydark] at (0, 4.10) {$%s\\text{ cm}$};
\\end{tikzpicture}
\\end{center}''' % d)

        du = ['$%s$ lít' % fmt_dec(v_dung)]
        da = random.choice(du)

        s_pool = [v_cau_lit, v_con_lai, v_sai1, v_sai2]
        s = []
        for val in s_pool:
            if val > 0 and val != v_dung:
                cand = '$%s$ lít' % fmt_dec(val)
                if cand != da and cand not in s:
                    s.append(cand)

        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)

        # Câu hỏi
        noidungcauhoi = ('''Một bể cá có dạng một phần của hình cầu với đường kính bằng $%s\\text{ cm}$ (như hình vẽ). Khi nuôi cá, bạn An thường đổ vào bể lượng nước có thể tích bằng $\\dfrac{%s}{%s}$ thể tích của hình cầu đó. Hỏi bạn An cần đổ vào bể bao nhiêu lít nước? (làm tròn kết quả đến hàng phần mười).%s'''
                         % (d, tu, mau, hinh_ve))

        # Các đáp án
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)

        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)

        # Nội dung lời giải
        tu_v = 4 * (R ** 3)
        r3_tu, r3_mau = Rational(tu_v, 3).p, Rational(tu_v, 3).q
        v_cau_tex = '%s\\pi' % r3_tu if r3_mau == 1 else '\\dfrac{%s\\pi}{%s}' % (r3_tu, r3_mau)

        loigiai = ('''Bán kính của hình cầu là: $R = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\\
Thể tích của hình cầu là:
$$V_{\\text{cầu}} = \\dfrac{4}{3}\\pi R^3 = \\dfrac{4}{3}\\pi \\cdot %s^3 = %s\\text{ (cm}^3\\text{)}.$$
Thể tích nước cần đổ vào bể là:
$$V_{\\text{nước}} = \\dfrac{%s}{%s} \\cdot %s\\text{ cm}^3 \\approx %s\\text{ cm}^3 = %s\\text{ lít}.$$'''
                   % (d, R, R, v_cau_tex, tu, mau, v_cau_tex,
                      Decimal(str(v_nuoc_lit * 1000.0)).quantize(Decimal('1'), rounding=ROUND_HALF_UP),
                      fmt_dec(v_dung)))

    # Xuất câu trắc nghiệm
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\choice \n' +
               '{' + str(list_1[1]) + '}\n' +
               '{' + str(list_1[2]) + '}\n' +
               '{' + str(list_1[3]) + '}\n' +
               '{' + str(list_1[0]) + '}\n' +
               '\\loigiai{' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

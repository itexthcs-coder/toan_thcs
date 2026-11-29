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
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.denominator in (2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100):
            s = f"{float(val):g}".replace('.', ',')
            return s
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    if isinstance(val, (float, Decimal)):
        s = f"{val:g}".replace('.', ',')
        return s
    return str(val)

def bt_dang12_p4_b4_c9_hh8(self):
    # Dạng 12: Trực tâm tam giác nhọn và hệ thức cát tuyến EF cắt BC tại K
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        kb = random.choice([3, 4, 6])
        bc = random.choice([5, 8, 9])
        kc = kb + bc
        kf = random.choice([2, 3, 4])
        while (kb * kc) % kf != 0:
            kf = random.choice([2, 3, 4, 6])
        ke = (kb * kc) // kf
        ef = ke - kf

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.5,0);\n'
            '\\coordinate (A) at (1.5,3.2);\n'
            '\\coordinate (E) at ($(A)!(B)!(C)$);\n'
            '\\coordinate (F) at ($(A)!(C)!(B)$);\n'
            '\\coordinate (K) at (intersection of E--F and B--C);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(E) (C)--(F) (K)--(E) (K)--(B);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (E) circle (1pt) node[above right] {$E$};\n'
            '\\fill (F) circle (1pt) node[above left] {$F$};\n'
            '\\fill (K) circle (1pt) node[below left] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ nhọn ($AB < AC$) có hai đường cao $BE$ và $CF$ ($E \\in AC, F \\in AB$). Đường thẳng $EF$ cắt tia đối của tia $BC$ tại điểm $K$.\\\\
a) Chứng minh rằng $\\Delta KBF \\backsim \\Delta KEC$.\\\\
b) Biết $KB = %s\\text{ cm}$, $BC = %s\\text{ cm}$ và $KF = %s\\text{ cm}$. Tính độ dài đoạn thẳng $EF$.'''
            % (kb, bc, kf)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Xét hai tam giác vuông $\\Delta ABE$ (vuông tại $E$) và $\\Delta ACF$ (vuông tại $F$) có góc nhọn $\\widehat{A}$ chung.\\\\
Suy ra $\\Delta ABE \\backsim \\Delta ACF$ (một cặp góc nhọn bằng nhau) $\\Rightarrow \\dfrac{AB}{AC} = \\dfrac{AE}{AF} \\Rightarrow \\dfrac{AE}{AB} = \\dfrac{AF}{AC}$.\\\\
Xét $\\Delta AEF$ và $\\Delta ABC$ có $\\widehat{A}$ chung và $\\dfrac{AE}{AB} = \\dfrac{AF}{AC}$ nên $\\Delta AEF \\backsim \\Delta ABC$ (c.g.c).\\\\
Suy ra $\\widehat{AFE} = \\widehat{ACB}$.\\\\
Mà $\\widehat{KFB} = \\widehat{AFE}$ (hai góc đối đỉnh) nên $\\widehat{KFB} = \\widehat{KCE}$.\\\\
Xét $\\Delta KBF$ và $\\Delta KEC$ có góc $\\widehat{K}$ chung và $\\widehat{KFB} = \\widehat{KCE}$.\\\\
Vậy $\\Delta KBF \\backsim \\Delta KEC$ (g.g).
\\item Ta có $KC = KB + BC = %s + %s = %s\\text{ (cm)}$.\\\\
Từ $\\Delta KBF \\backsim \\Delta KEC$ (chứng minh ở câu a), ta suy ra:\\\\
$\\dfrac{KB}{KE} = \\dfrac{KF}{KC} \\Rightarrow KE = \\dfrac{KB \\cdot KC}{KF} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$.\\\\
Vì $F$ nằm giữa $K$ và $E$ nên $EF = KE - KF = %s - %s = %s\\text{ (cm)}$.
\\end{enumEX}'''
            % (hinh_ve, kb, bc, kc, kb, kc, kf, ke, ke, kf, ef)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

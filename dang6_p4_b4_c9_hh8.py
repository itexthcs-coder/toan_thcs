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

def bt_dang6_p4_b4_c9_hh8(self):
    # Dạng 6: Tam giác cân và hai đường cao
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k = randint(1, 3)
        ab = 5 * k
        bc = 6 * k
        hc = 3 * k
        ah = 4 * k
        kc = Fraction(hc * bc, ab)
        bk = Fraction(ah * bc, ab)

        s_kc = fmt_vn(kc)
        s_bk = fmt_vn(bk)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.4,0);\n'
            '\\coordinate (H) at (2.2,0);\n'
            '\\coordinate (A) at (2.2,3.4);\n'
            '\\coordinate (K) at ($(A)!(B)!(C)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (B)--(K);\n'
            '\\draw (H) rectangle ($(H)+(0.22,0.22)$);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[left] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (K) circle (1pt) node[above right] {$K$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ cân tại $A$ có đáy $BC = %s\\text{ cm}$, cạnh bên $AB = %s\\text{ cm}$. Kẻ các đường cao $AH$ và $BK$ ($H \\in BC, K \\in AC$).\\\\
a) Chứng minh $\\Delta BKC \\backsim \\Delta AHC$.\\\\
b) Tính độ dài các đoạn thẳng $KC$ và $BK$.'''
            % (bc, ab)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Xét hai tam giác vuông $\\Delta BKC$ (vuông tại $K$) và $\\Delta AHC$ (vuông tại $H$) có góc nhọn $\\widehat{C}$ chung.\\\\
Vậy $\\Delta BKC \\backsim \\Delta AHC$ (một cặp góc nhọn bằng nhau).
\\item Vì $\\Delta ABC$ cân tại $A$ có đường cao $AH$ nên $AH$ đồng thời là đường trung tuyến của $\\Delta ABC$.\\\\
Suy ra $HB = HC = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ (cm)}$ và $AC = AB = %s\\text{ cm}$.\\\\
Áp dụng định lí Pythagore cho $\\Delta AHC$ vuông tại $H$, ta có:\\\\
$AH^2 = AC^2 - HC^2 = %s^2 - %s^2 = %s \\Rightarrow AH = %s\\text{ (cm)}$.\\\\
Vì $\\Delta BKC \\backsim \\Delta AHC$ nên ta có tỉ số các cạnh tương ứng:\\\\
$\\dfrac{KC}{HC} = \\dfrac{BK}{AH} = \\dfrac{BC}{AC}$.\\\\
Thay số, ta tính được:\\\\
$KC = \\dfrac{HC \\cdot BC}{AC} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$;\\\\
$BK = \\dfrac{AH \\cdot BC}{AC} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$.
\\end{enumEX}'''
            % (hinh_ve, bc, hc, ab, ab, hc, ah*ah, ah, hc, bc, ab, s_kc, ah, bc, ab, s_bk)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

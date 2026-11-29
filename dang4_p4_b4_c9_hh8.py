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

def bt_dang4_p4_b4_c9_hh8(self):
    # Dạng 4: Hình vuông và hai tam giác vuông đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([6, 9, 12, 15])
        bm = a // 3
        mc = a - bm
        ce = Fraction(bm * mc, a)
        am_sq = a * a + bm * bm
        me_sq = Fraction(mc * mc, 1) + ce * ce
        s_ame = Fraction(am_sq * mc, 2 * a)

        s_ce = fmt_vn(ce)
        s_same = fmt_vn(s_ame)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,3.5);\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (3.5,0);\n'
            '\\coordinate (D) at (3.5,3.5);\n'
            '\\coordinate (M) at (1.2,0);\n'
            '\\coordinate (E) at (3.5,0.8);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (A)--(M)--(E)--cycle;\n'
            '\\draw (B) rectangle ($(B)+(0.22,0.22)$);\n'
            '\\draw (C) rectangle ($(C)+(-0.22,0.22)$);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (M) circle (1pt) node[below] {$M$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho hình vuông $ABCD$ có cạnh bằng $%s\\text{ cm}$. Trên cạnh $BC$ lấy điểm $M$ sao cho $BM = %s\\text{ cm}$. Qua $M$ kẻ đường thẳng vuông góc với $AM$ cắt cạnh $CD$ tại $E$.\\\\
a) Chứng minh $\\Delta ABM \\backsim \\Delta MCE$.\\\\
b) Tính độ dài đoạn thẳng $CE$ và diện tích $\\Delta AME$.'''
            % (a, bm)
        )

        loigiai = (
            '''%s
\\begin{enumEX}[a)]{1}
\\item Vì $AM \\perp ME$ tại $M$ nên $\\widehat{AME} = 90^\\circ$, suy ra $\\widehat{AMB} + \\widehat{EMC} = 180^\\circ - 90^\\circ = 90^\\circ$.\\\\
Mặt khác, $\\Delta ABM$ vuông tại $B$ nên $\\widehat{BAM} + \\widehat{AMB} = 90^\\circ$.\\\\
Do đó $\\widehat{BAM} = \\widehat{EMC}$ (cùng phụ với $\\widehat{AMB}$).\\\\
Xét hai tam giác vuông $\\Delta ABM$ (vuông tại $B$) và $\\Delta MCE$ (vuông tại $C$) có $\\widehat{BAM} = \\widehat{EMC}$.\\\\
Vậy $\\Delta ABM \\backsim \\Delta MCE$ (một cặp góc nhọn bằng nhau).
\\item Ta có $MC = BC - BM = %s - %s = %s\\text{ (cm)}$.\\\\
Vì $\\Delta ABM \\backsim \\Delta MCE$ nên $\\dfrac{AB}{MC} = \\dfrac{BM}{CE} \\Rightarrow CE = \\dfrac{BM \\cdot MC}{AB} = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (cm)}$.\\\\
Áp dụng định lí Pythagore cho $\\Delta ABM$: $AM^2 = AB^2 + BM^2 = %s^2 + %s^2 = %s$.\\\\
Vì $\\Delta ABM \\backsim \\Delta MCE$ theo tỉ số $k = \\dfrac{AB}{MC} = \\dfrac{%s}{%s}$ nên $ME = AM \\cdot \\dfrac{MC}{AB}$.\\\\
Do $\\Delta AME$ vuông tại $M$ nên diện tích $\\Delta AME$ là:\\\\
$S_{\\Delta AME} = \\dfrac{1}{2} AM \\cdot ME = \\dfrac{1}{2} AM^2 \\cdot \\dfrac{MC}{AB} = \\dfrac{1}{2} \\cdot %s \\cdot \\dfrac{%s}{%s} = %s\\text{ (cm}^2\\text{)}$.
\\end{enumEX}'''
            % (hinh_ve, a, bm, mc, bm, mc, a, s_ce, a, bm, am_sq, a, mc, am_sq, mc, a, s_same)
        )

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

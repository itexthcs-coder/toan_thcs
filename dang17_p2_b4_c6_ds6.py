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


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _fmt_raw_frac(p, q):
    return '\\dfrac{%s}{%s}' % (p, q)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _fmt_mixed(f):
    f = Fraction(f)
    q = f.numerator // f.denominator
    r = f.numerator % f.denominator
    if r == 0:
        return str(q)
    return '%s\\dfrac{%s}{%s}' % (q, r, f.denominator)

def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang17_p2_b4_c6_ds6(self):
    # Dạng 17 (Ứng dụng): Bài toán chuyển động quãng đường - vận tốc - thời gian phân số (TikZ)
    while True:
        v1 = random.choice([12, 15, 18, 20, 24])
        m1 = random.choice([20, 25, 40, 45])
        t1 = Fraction(m1, 60)
        s1 = v1 * t1
        s2 = Fraction(random.choice([7, 9, 11]), random.choice([2, 3, 4]))
        v2 = random.choice([12, 15, 16, 18])
        t2 = s2 / v2
        if t1.denominator > 1 and s2.denominator > 1 and t2.denominator > 1 and s1 != s2:
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (9,0);\n'
        '\\fill (0,0) circle (1.5pt) node[below=3pt] {$A$};\n'
        '\\fill (4.5,0) circle (1.5pt) node[below=3pt] {$C$};\n'
        '\\fill (9,0) circle (1.5pt) node[below=3pt] {$B$};\n'
        '\\node[above=3pt] at (2.25,0) {$%s\\text{ km/h},\\;%s\\text{ phút}$};\n'
        '\\node[above=3pt] at (6.75,0) {$%s\\text{ km},\\;%s\\text{ km/h}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (v1, m1, _fmt_frac(s2), v2)

    noidungcauhoi = ('Một người đi xe đạp từ $A$ đến $B$ qua điểm nghỉ $C$: trên quãng đường $AC$ người đó đi với vận tốc $%s\\text{ km/h}$ trong $%s$ phút; trên quãng đường $CB$ dài $%s\\text{ km}$ người đó đi với vận tốc $%s\\text{ km/h}$. Xét tính đúng, sai của các khẳng định sau:\n%s' % (
        v1, m1, _fmt_frac(s2), v2, tikz
    ))

    l1 = [
        ('\\True Thời gian người đó đi hết quãng đường $AC$ là $%s$ giờ' % _fmt_frac(t1),
         'Đúng. $%s$ phút $= \\dfrac{%s}{60} = %s$ giờ.' % (m1, m1, _fmt_frac(t1))),
        ('Thời gian người đó đi hết quãng đường $AC$ là $%s$ giờ' % _fmt_frac(Fraction(m1, 100)),
         'Sai. Một giờ có $60$ phút nên $%s$ phút $= \\dfrac{%s}{60} = %s$ giờ.' % (m1, m1, _fmt_frac(t1)))
    ]
    l2 = [
        ('\\True Độ dài quãng đường $AC$ bằng $%s\\text{ km}$' % _fmt_frac(s1),
         'Đúng. Quãng đường $AC$ dài $%s \\cdot %s = %s\\text{ km}$.' % (v1, _fmt_frac(t1), _fmt_frac(s1))),
        ('Độ dài quãng đường $AC$ là $%s\\text{ km}$' % (v1 * m1),
         'Sai. Cần đổi thời gian ra giờ rồi mới nhân với vận tốc $%s\\text{ km/h}$, được $%s\\text{ km}$.' % (v1, _fmt_frac(s1)))
    ]
    l3 = [
        ('\\True Thời gian người đó đi hết quãng đường $CB$ là $%s$ giờ' % _fmt_frac(t2),
         'Đúng. Thời gian đi $CB$ là $%s : %s = %s$ giờ.' % (_fmt_frac(s2), v2, _fmt_frac(t2))),
        ('Thời gian người đó đi hết quãng đường $CB$ là $%s$ giờ' % _fmt_frac(s2 * v2),
         'Sai. Muốn tính thời gian ta lấy quãng đường chia cho vận tốc: $%s : %s = %s$ giờ.' % (_fmt_frac(s2), v2, _fmt_frac(t2)))
    ]
    total_s = s1 + s2
    l4 = [
        ('\\True Tổng độ dài quãng đường $AB$ bằng $%s\\text{ km}$' % _fmt_frac(total_s),
         'Đúng. $AB = AC + CB = %s + %s = %s\\text{ km}$.' % (_fmt_frac(s1), _fmt_frac(s2), _fmt_frac(total_s))),
        ('Quãng đường $AC$ ngắn hơn quãng đường $CB$' if s1 > s2 else 'Quãng đường $AC$ dài hơn quãng đường $CB$',
         'Sai. Vì $AC = %s\\text{ km}$ và $CB = %s\\text{ km}$.' % (_fmt_frac(s1), _fmt_frac(s2)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])

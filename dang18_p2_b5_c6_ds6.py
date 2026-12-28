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

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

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

def bt_dang18_p2_b5_c6_ds6(self):
    # Dạng 18 (Ứng dụng): Bài toán đi xe đạp vs đi bộ đến trường (mở rộng Bài 6.43, TikZ)
    while True:
        v1 = random.choice([12, 15, 16, 18])
        t1 = Fraction(random.choice([1, 2]), random.choice([4, 5, 6]))
        S = v1 * t1
        v2 = random.choice([4, 5, 6])
        t2 = S / v2
        if t1.denominator > 1 and t2.denominator > 1 and 60 % t1.denominator == 0 and 60 % t2.denominator == 0:
            break

    mins1 = int(t1 * 60)
    mins2 = int(t2 * 60)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (7,0);\n'
        '\\fill (0,0) circle (1.5pt) node[below=3pt] {Nhà};\n'
        '\\fill (7,0) circle (1.5pt) node[below=3pt] {Trường};\n'
        '\\node[above=4pt] at (3.5,0) {Đi xe đạp: $%s\\text{ km/h}$, hết $%s$ giờ};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (v1, _fmt_frac(t1))

    noidungcauhoi = ('Hằng ngày bạn Hà đi xe đạp từ nhà đến trường với vận tốc $%s\\text{ km/h}$ hết $%s$ giờ. Hôm nay xe đạp bị hỏng nên Hà phải đi bộ đến trường với vận tốc $%s\\text{ km/h}$. Xét tính đúng, sai của các khẳng định sau:\n%s' % (
        v1, _fmt_frac(t1), v2, tikz
    ))

    l1 = [
        ('\\True Quãng đường từ nhà bạn Hà đến trường dài $%s\\text{ km}$' % _fmt_frac(S),
         'Đúng. Quãng đường dài $%s \\cdot %s = %s\\text{ km}$.' % (v1, _fmt_frac(t1), _fmt_frac(S))),
        ('Quãng đường từ nhà bạn Hà đến trường dài $%s\\text{ km}$' % _fmt_frac(Fraction(v1) / t1),
         'Sai. Phải lấy vận tốc nhân với thời gian: $%s \\cdot %s = %s\\text{ km}$.' % (v1, _fmt_frac(t1), _fmt_frac(S)))
    ]
    l2 = [
        ('\\True Thời gian đi bộ từ nhà đến trường của Hà là $%s$ giờ' % _fmt_frac(t2),
         'Đúng. Thời gian đi bộ là $%s : %s = %s$ giờ.' % (_fmt_frac(S), v2, _fmt_frac(t2))),
        ('Thời gian đi bộ từ nhà đến trường của Hà là $%s$ giờ' % _fmt_frac(S * v2),
         'Sai. Thời gian bằng quãng đường chia cho vận tốc, được $%s$ giờ.' % _fmt_frac(t2))
    ]
    l3 = [
        ('\\True Đổi ra phút, hôm nay Hà đi bộ hết $%s$ phút' % mins2,
         'Đúng. $%s$ giờ $= %s \\cdot 60 = %s$ phút.' % (_fmt_frac(t2), _fmt_frac(t2), mins2)),
        ('Thời gian đi xe đạp hằng ngày của Hà là $%s$ phút' % (mins1 + 10),
         'Sai. $%s$ giờ $= %s \\cdot 60 = %s$ phút.' % (_fmt_frac(t1), _fmt_frac(t1), mins1))
    ]
    diff_mins = mins2 - mins1
    l4 = [
        ('\\True Hôm nay Hà đi đến trường mất nhiều thời gian hơn ngày thường đúng $%s$ phút' % diff_mins,
         'Đúng. Vì đi bộ hết $%s$ phút còn đi xe đạp hết $%s$ phút nên nhiều hơn $%s - %s = %s$ phút.' % (mins2, mins1, mins2, mins1, diff_mins)),
        ('Thời gian đi bộ gấp $2$ lần thời gian đi xe đạp' if mins2 != 2 * mins1 else 'Thời gian đi bộ bằng một nửa thời gian đi xe đạp',
         'Sai. Tỉ số thời gian đi bộ và đi xe đạp là $%s : %s = %s$.' % (mins2, mins1, _fmt_frac(Fraction(mins2, mins1))))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])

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

def bt_dang13_p2_b5_c6_ds6(self):
    # Dạng 13: Bài toán cân thăng bằng toán học (mở rộng Bài 6.50, TikZ)
    while True:
        n = random.choice([4, 5, 7, 8])
        m = random.choice([i for i in range(2, n) if math.gcd(i, n) == 1])
        f_rem = Fraction(n - m, n)
        w = (n - m) * random.choice([1, 2])
        x_val = Fraction(w, 1) / f_rem  # x = w * n / (n - m) = n * k
        p = random.choice([2, 3, 4])
        if x_val.denominator == 1 or x_val.denominator in (2, 4, 5):
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (2.8,0) -- (3.2,0) -- (3,0.4) -- cycle;\n'
        '\\draw[line width=1pt] (0.5,0.4) -- (5.5,0.4);\n'
        '\\draw[line width=1pt] (0.5,0.4) -- (0.5,1.0);\n'
        '\\draw[line width=1pt] (5.5,0.4) -- (5.5,1.0);\n'
        '\\draw[line width=1pt] (-0.4,1.0) rectangle (1.4,2.1);\n'
        '\\node at (0.5,1.55) {Khối $x$};\n'
        '\\draw[line width=1pt] (3.9,1.0) rectangle (5.4,2.1);\n'
        '\\node at (4.65,1.55) {$\\dfrac{%s}{%s} x$};\n'
        '\\draw[line width=1pt] (5.6,1.0) rectangle (6.9,2.1);\n'
        '\\node at (6.25,1.55) {$%s\\text{ kg}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (m, n, w)

    noidungcauhoi = ('Trên một chiếc cân đang ở vị trí thăng bằng (như hình vẽ): đĩa cân bên trái đặt một khối nặng $x\\text{ (kg)}$, đĩa cân bên phải đặt một phần khối bằng $\\dfrac{%s}{%s}$ khối đó cùng quả cân nặng $%s\\text{ kg}$. Xét tính đúng, sai của các khẳng định sau:\n%s' % (
        m, n, w, tikz
    ))

    l1 = [
        ('\\True Đẳng thức biểu thị sự thăng bằng của hai đĩa cân là $x = \\dfrac{%s}{%s}x + %s$' % (m, n, w),
         'Đúng. Hai đĩa cân bằng nhau nên khối lượng đĩa trái bằng khối lượng đĩa phải: $x = \\dfrac{%s}{%s}x + %s$.' % (m, n, w)),
        ('Từ sự thăng bằng của cân ta suy ra $x + \\dfrac{%s}{%s}x = %s$' % (m, n, w),
         'Sai. Phương trình đúng là $x = \\dfrac{%s}{%s}x + %s \\Rightarrow x - \\dfrac{%s}{%s}x = %s$.' % (m, n, w, m, n, w))
    ]
    l2 = [
        ('\\True Quả cân $%s\\text{ kg}$ ứng với $\\dfrac{%s}{%s}$ khối lượng của khối $x$' % (w, n - m, n),
         'Đúng. $x - \\dfrac{%s}{%s}x = \\dfrac{%s}{%s}x = %s$.' % (m, n, n - m, n, w)),
        ('Quả cân $%s\\text{ kg}$ ứng với $\\dfrac{%s}{%s}$ khối lượng của khối $x$' % (w, m, n),
         'Sai. $1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (m, n, n - m, n))
    ]
    l3 = [
        ('\\True Khối lượng của khối $x$ bằng $%s\\text{ kg}$' % _fmt_frac(x_val),
         'Đúng. $x = %s : \\dfrac{%s}{%s} = %s\\text{ kg}$.' % (w, n - m, n, _fmt_frac(x_val))),
        ('Khối lượng của khối $x$ bằng $%s\\text{ kg}$' % _fmt_frac(Fraction(w * n, m)),
         'Sai. Phải chia $%s$ cho $\\dfrac{%s}{%s}$, được $x = %s\\text{ kg}$.' % (w, n - m, n, _fmt_frac(x_val)))
    ]
    l4 = [
        ('\\True Tổng khối lượng của $%s$ khối như vậy bằng $%s\\text{ kg}$' % (p, _fmt_frac(p * x_val)),
         'Đúng. $%s \\cdot %s = %s\\text{ kg}$.' % (p, _fmt_frac(x_val), _fmt_frac(p * x_val))),
        ('Tổng khối lượng trên cả hai đĩa cân là $%s\\text{ kg}$' % _fmt_frac(x_val + w),
         'Sai. Mỗi đĩa cân nặng $%s\\text{ kg}$ nên cả hai đĩa cân nặng $2 \\cdot %s = %s\\text{ kg}$.' % (_fmt_frac(x_val), _fmt_frac(x_val), _fmt_frac(2 * x_val)))
    ]

    return _build_tfn_content(noidungcauhoi, [l1, l2, l3, l4])

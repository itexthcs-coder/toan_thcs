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


def bt_dang21_p1_b3_c6_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)

    if dang == '1':
        a_sym = symbols('a')
        while True:
            s_val = random.choice([2, 3, 4, 5])
            p_val = random.choice([3, 4, 5, 6])
            k_val = random.choice([1, -1, 2])
            # PT: x^2 - s*x - p = 0 => x1 + x2 = s, x1*x2 = -p
            # He thuc: x1^2/x2 + (a^2 + k*a)x1 = x1 - x2
            # => x1^2 + x2^2 = (1 - a^2 - k*a)(-p)
            # => p*a^2 + p*k*a - (s^2 + 3*p) = 0
            disc_a = (p_val * k_val) ** 2 + 4 * p_val * (s_val ** 2 + 3 * p_val)
            if math.isqrt(disc_a) ** 2 != disc_a:
                break

        pt_x_str = latex(x**2 - s_val * x - p_val)
        expr_a_poly = expand(a_sym**2 + k_val * a_sym)
        expr_a_str = latex(expr_a_poly)

        # Giai pt an a: p*a^2 + p*k*a - (s^2 + 3*p) = 0
        pt_a = Eq(p_val * a_sym**2 + p_val * k_val * a_sym - (s_val**2 + 3 * p_val), 0)
        sols = solve(pt_a, a_sym)
        sol_sorted = sorted(sols, key=lambda v: float(v.evalf()))
        r1, r2 = sol_sorted[0], sol_sorted[1]

        du = ['$a \\in \\left\\{%s;\\, %s\\right\\}$' % (latex(r1), latex(r2))]
        da = random.choice(du)

        # Nhieu: doi dau k, hoac sai cong thuc x1^2 + x2^2 = s^2 - 2p thay vi s^2 + 2p, hoac quen chuyen ve
        def get_real_sols(eq_obj):
            raw_s = [v for v in solve(eq_obj, a_sym) if v.is_real]
            return sorted(raw_s, key=lambda v: float(v.evalf()))

        sols_w1 = get_real_sols(Eq(p_val * a_sym**2 - p_val * k_val * a_sym - (s_val**2 + 3 * p_val), 0))
        sols_w2 = get_real_sols(Eq(p_val * a_sym**2 + p_val * k_val * a_sym - (s_val**2 + p_val), 0))
        sols_w3 = get_real_sols(Eq(p_val * a_sym**2 - p_val * k_val * a_sym - (s_val**2 + p_val), 0))
        sols_w4 = get_real_sols(Eq(p_val * a_sym**2 + p_val * k_val * a_sym - (s_val**2 + 5 * p_val), 0))
        sols_w5 = get_real_sols(Eq(p_val * a_sym**2 + p_val * k_val * a_sym - abs(s_val**2 - p_val) - 1, 0))

        s = []
        for sw in [sols_w1, sols_w2, sols_w3, sols_w4, sols_w5]:
            if len(sw) == 2:
                cand = '$a \\in \\left\\{%s;\\, %s\\right\\}$' % (latex(sw[0]), latex(sw[1]))
                if cand != da and cand not in s:
                    s.append(cand)
        while len(s) < 3:
            cand = '$a \\in \\left\\{%s;\\, %s\\right\\}$' % (latex(r1 + len(s) + 1), latex(r2 + len(s) + 1))
            if cand != da and cand not in s:
                s.append(cand)

        das1 = random.choice(s)
        s.remove(das1)
        das2 = random.choice(s)
        s.remove(das2)
        das3 = random.choice(s)

        # Câu hỏi
        noidungcauhoi = ('''Gọi $x_1, x_2$ là hai nghiệm của phương trình $%s = 0$. Các giá trị của tham số $a$ để $\\dfrac{x_1^2}{x_2} + (%s)x_1 = x_1 - x_2$ là'''
                         % (pt_x_str, expr_a_str))

        # Các đáp án
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)

        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)

        # Nội dung lời giải
        sum_sq = s_val ** 2 + 2 * p_val
        pt_a_rutgon = latex(simplify(pt_a.lhs / math.gcd(math.gcd(p_val, abs(p_val * k_val)), s_val**2 + 3 * p_val)))
        loigiai = ('''Phương trình $%s = 0$ có $\\Delta = (-%s)^2 - 4 \\cdot 1 \\cdot (-%s) = %s > 0$ và tích $x_1 x_2 = -%s \\neq 0$, nên phương trình luôn có hai nghiệm phân biệt $x_1, x_2$ khác $0$.\\\\
Theo định lí Viète, ta có: $x_1 + x_2 = %s$ và $x_1 x_2 = -%s$.\\\\
Nhân cả hai vế của đẳng thức đã cho với $x_2 \\neq 0$, ta được:
$$x_1^2 + (%s)x_1 x_2 = x_1 x_2 - x_2^2 \\Leftrightarrow x_1^2 + x_2^2 = (1 - (%s))x_1 x_2.$$
Ta có $x_1^2 + x_2^2 = (x_1 + x_2)^2 - 2x_1 x_2 = %s^2 - 2 \\cdot (-%s) = %s$.\\\\
Thay vào đẳng thức trên, ta được:
$$%s = (1 - %s) \\cdot (-%s) \\Leftrightarrow %s = 0 \\Leftrightarrow a = %s \\text{ hoặc } a = %s.$$'''
                   % (pt_x_str, s_val, p_val, s_val**2 + 4 * p_val, p_val,
                      s_val, p_val,
                      expr_a_str, expr_a_str,
                      s_val, p_val, sum_sq,
                      sum_sq, expr_a_str, p_val, pt_a_rutgon, latex(r1), latex(r2)))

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

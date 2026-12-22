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


def bt_dang13_p4_b1_c1_ds8(self):
    # Dạng 13: Nhân hai đơn thức ba biến hệ số phân số, xác định thành phần và tính giá trị
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pos_fracs = [Rational(2, 3), Rational(3, 4), Rational(3, 5), Rational(4, 5), Rational(5, 6), Rational(2, 5), Rational(5, 8)]
        neg_fracs = [Rational(-8, 9), Rational(-9, 4), Rational(-10, 9), Rational(-15, 8), Rational(-6, 5), Rational(-9, 10)]
        while True:
            if random.choice([True, False]):
                f1 = random.choice(pos_fracs)
                f2 = random.choice(neg_fracs)
            else:
                f1 = random.choice(neg_fracs)
                f2 = random.choice(pos_fracs)
            hs_c = f1 * f2
            if abs(hs_c) != 1:
                break

        a1, b1, c1 = random.randint(1, 3), random.randint(1, 3), random.randint(1, 3)
        a2, b2, c2 = random.randint(1, 3), random.randint(1, 3), random.randint(1, 3)
        ax, by, cz = a1 + a2, b1 + b2, c1 + c2
        bac_c = ax + by + cz

        val_pool_int = [Rational(-3), Rational(-2), Rational(-1), Rational(1), Rational(2), Rational(3)]
        val_pool_frac = [Rational(1, 2), Rational(-1, 2), Rational(1, 3), Rational(-1, 3)]
        frac_idx = random.choice([0, 1, 2])
        vals = [random.choice(val_pool_int) for _ in range(3)]
        vals[frac_idx] = random.choice(val_pool_frac)
        x0, y0, z0 = vals

        gt_c = hs_c * (x0 ** ax) * (y0 ** by) * (z0 ** cz)

        def fmt_vp(v, e):
            return v if e == 1 else '%s^{%s}' % (v, e)

        def fmt_frac_tex(r):
            r = Rational(r)
            if r.q == 1:
                return str(r.p)
            if r < 0:
                return '-\\frac{%s}{%s}' % (abs(r.p), r.q)
            return '\\frac{%s}{%s}' % (r.p, r.q)

        def fmt_par_tex(r):
            r = Rational(r)
            s = fmt_frac_tex(r)
            return '\\left(%s\\right)' % s if (r < 0 or r.q != 1) else s

        def fmt_pow_val(r, e):
            base = fmt_par_tex(r)
            return base if e == 1 else '%s^{%s}' % (base, e)

        def fmt_eval(r):
            r = Rational(r)
            if r.q == 1:
                return str(r.p)
            return fmt_frac_tex(r)

        var_a = '%s%s%s' % (fmt_vp('x', a1), fmt_vp('y', b1), fmt_vp('z', c1))
        var_b = '%s%s%s' % (fmt_vp('x', a2), fmt_vp('y', b2), fmt_vp('z', c2))
        var_c = '%s%s%s' % (fmt_vp('x', ax), fmt_vp('y', by), fmt_vp('z', cz))

        f1_tex = fmt_frac_tex(f1)
        f2_tex = fmt_frac_tex(f2)
        f2_par = '\\left(%s\\right)' % f2_tex if f2 < 0 else f2_tex
        b_par = '\\left(%s%s\\right)' % (f2_tex, var_b) if f2 < 0 else '%s%s' % (f2_tex, var_b)
        c_coef = latex(hs_c)
        c_coef_par = '\\left(%s\\right)' % c_coef if hs_c < 0 else c_coef

        x0_s = fmt_eval(x0)
        y0_s = fmt_eval(y0)
        z0_s = fmt_eval(z0)

        px0 = fmt_eval(x0 ** ax)
        py0 = fmt_eval(y0 ** by)
        pz0 = fmt_eval(z0 ** cz)
        px0_par = '\\left(%s\\right)' % px0 if (x0 ** ax < 0) else px0
        py0_par = '\\left(%s\\right)' % py0 if (y0 ** by < 0) else py0
        pz0_par = '\\left(%s\\right)' % pz0 if (z0 ** cz < 0) else pz0

        noidungcauhoi = ('Cho hai đơn thức $A = %s%s$ và $B = %s%s$. \\\\\n'
                         'a) Tính tích $C = A \\cdot B$, rồi xác định hệ số, phần biến và bậc của đơn thức $C$. \\\\\n'
                         'b) Tính giá trị của đơn thức $C$ tại $x = %s$; $y = %s$; $z = %s$.'
                         % (f1_tex, var_a, f2_tex, var_b, x0_s, y0_s, z0_s))

        loigiai = ('\\begin{enumEX}[a)]{1} \n'
                   '\\item Ta có:\n'
                   '\\begin{align*}\n'
                   'C &= A \\cdot B = \\left(%s%s\\right) \\cdot %s \\\\\n'
                   '&= \\left[%s \\cdot %s\\right](%s \\cdot %s)(%s \\cdot %s)(%s \\cdot %s) \\\\\n'
                   '&= %s%s.\n'
                   '\\end{align*}\n'
                   'Đơn thức thu gọn $C$ có hệ số là $%s$, phần biến là $%s$ và bậc là $%s + %s + %s = %s$. \n'
                   '\\item Thay $x = %s$; $y = %s$; $z = %s$ vào $C$, ta được:\n'
                   '\\begin{align*}\n'
                   'C = %s \\cdot %s \\cdot %s \\cdot %s = %s \\cdot %s \\cdot %s \\cdot %s = %s.\n'
                   '\\end{align*} \n'
                   '\\end{enumEX} \n'
                   % (f1_tex, var_a, b_par,
                      f1_tex, f2_par, fmt_vp('x', a1), fmt_vp('x', a2), fmt_vp('y', b1), fmt_vp('y', b2), fmt_vp('z', c1), fmt_vp('z', c2),
                      c_coef, var_c,
                      c_coef, var_c, ax, by, cz, bac_c,
                      x0_s, y0_s, z0_s,
                      c_coef_par, fmt_pow_val(x0, ax), fmt_pow_val(y0, by), fmt_pow_val(z0, cz),
                      c_coef_par, px0_par, py0_par, pz0_par, latex(gt_c)))

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

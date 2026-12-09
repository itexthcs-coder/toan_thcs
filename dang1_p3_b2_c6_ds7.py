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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang1_p3_b2_c6_ds7(self):
    # Dạng 1: Tìm giá trị biểu thức tuyến tính từ dãy 3 tỉ số và điều kiện bậc nhất có hệ số
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            a, b, c = random.sample([2, 3, 4, 5, 6, 7], 3)
            m = random.choice([2, 3, 4])
            n = random.choice([2, 3, 4])
            p = random.choice([-3, -2, -1, 1, 2, 3])
            mau_so = m * a + n * b + p * c
            if mau_so > 0 and mau_so != 1:
                k = random.choice([-4, -3, -2, 2, 3, 4, 5])
                S = k * mau_so
                u = random.choice([-2, -1, 1, 2])
                v = random.choice([-2, -1, 1, 2])
                w = random.choice([-2, -1, 1, 2])
                P_val = u * (k * a) + v * (k * b) + w * (k * c)
                if -999 <= P_val <= 9999 and len(str(P_val)) <= 4 and abs(S) <= 500:
                    break

        x_val = k * a
        y_val = k * b
        z_val = k * c

        def fmt_term(coef, var, is_first=False):
            if is_first:
                if coef == 1:
                    return '%s' % var
                elif coef == -1:
                    return '-%s' % var
                else:
                    return '%s%s' % (coef, var)
            else:
                if coef == 1:
                    return '+ %s' % var
                elif coef == -1:
                    return '- %s' % var
                elif coef > 0:
                    return '+ %s%s' % (coef, var)
                else:
                    return '- %s%s' % (abs(coef), var)

        bt_dk = '%s %s %s' % (fmt_term(m, 'x', True), fmt_term(n, 'y'), fmt_term(p, 'z'))
        bt_P = '%s %s %s' % (fmt_term(u, 'x', True), fmt_term(v, 'y'), fmt_term(w, 'z'))

        str_mx = 'x' if m == 1 else '%sx' % m
        str_ny = 'y' if n == 1 else '%sy' % n
        if p == 1:
            str_pz = 'z'
            dau_p = '+'
        elif p == -1:
            str_pz = 'z'
            dau_p = '-'
        elif p > 0:
            str_pz = '%sz' % p
            dau_p = '+'
        else:
            str_pz = '%sz' % abs(p)
            dau_p = '-'

        ma = m * a
        nb = n * b
        pc = p * c
        str_pc = '+ %s' % pc if pc > 0 else '- %s' % abs(pc)

        kq_str = str(P_val)

        noidungcauhoi = ("""Cho ba số $x, y, z$ thỏa mãn $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s}$ và $%s = %s$. Tính giá trị của biểu thức $P = %s$."""
                         % (a, b, c, bt_dk, S, bt_P))

        dapan = '\\shortans[0]{$%s$}\n' % kq_str

        loigiai = ("""Ta có $\\frac{x}{%s} = \\frac{y}{%s} = \\frac{z}{%s}$ suy ra $\\frac{%s}{%s} = \\frac{%s}{%s} = \\frac{%s}{%s}$.\\\\
Áp dụng tính chất của dãy tỉ số bằng nhau, ta có:\\\\
$\\frac{%s}{%s} = \\frac{%s}{%s} = \\frac{%s}{%s} = \\frac{%s}{%s + %s %s} = \\frac{%s}{%s} = %s$.\\\\
Suy ra:\\\\
$x = %s \\cdot %s = %s$;\\\\
$y = %s \\cdot %s = %s$;\\\\
$z = %s \\cdot %s = %s$.\\\\
Thay $x = %s, y = %s, z = %s$ vào biểu thức $P$, ta được:\\\\
$P = %s \\cdot (%s) + (%s) \\cdot (%s) + (%s) \\cdot (%s) = %s$."""
                   % (a, b, c,
                      str_mx, ma, str_ny, nb, str_pz, abs(pc),
                      str_mx, ma, str_ny, nb, str_pz, abs(pc),
                      bt_dk, ma, nb, str_pc, S, mau_so, k,
                      k, a, x_val,
                      k, b, y_val,
                      k, c, z_val,
                      x_val, y_val, z_val,
                      u, x_val, v, y_val, w, z_val, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

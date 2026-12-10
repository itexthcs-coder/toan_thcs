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
from mpl_toolkits.mplot3d import Axes3D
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

def fmt_poly(coeffs):
    # coeffs: list of (deg, coeff) sorted descending or dict {deg: coeff}
    if isinstance(coeffs, dict):
        items = sorted(coeffs.items(), key=lambda t: -t[0])
    else:
        items = sorted(coeffs, key=lambda t: -t[0])
    parts = []
    for deg, c in items:
        if c == 0:
            continue
        if isinstance(c, float):
            c_str = str(round(c, 4)).replace('.', ',')
            if c_str.endswith(',0'):
                c_str = c_str[:-2]
        else:
            c_str = str(c)
        sign = '+' if c > 0 else '-'
        abs_c = abs(c)
        if isinstance(abs_c, float):
            abs_str = str(round(abs_c, 4)).replace('.', ',')
            if abs_str.endswith(',0'):
                abs_str = abs_str[:-2]
        else:
            abs_str = str(abs_c)
        if deg == 0:
            term = abs_str
        elif deg == 1:
            term = 'x' if abs_c == 1 else '%sx' % abs_str
        else:
            term = 'x^{%s}' % deg if abs_c == 1 else '%sx^{%s}' % (abs_str, deg)
        if not parts:
            parts.append(term if c > 0 else '-%s' % term)
        else:
            parts.append('%s %s' % (sign, term))
    return ' '.join(parts) if parts else '0'

def fmt_num(val):
    if isinstance(val, float):
        s = str(round(val, 4)).replace('.', ',')
        if s.endswith(',0'):
            s = s[:-2]
        return s
    return str(val)

def fmt_vn_int(n):
    sign = '-' if n < 0 else ''
    s = str(abs(int(n)))
    groups = []
    while s:
        groups.append(s[-3:])
        s = s[:-3]
    return sign + '\\,'.join(reversed(groups))

def bt_dang9_p4_b3_c7_ds7(self):
    # Dạng 9: Tìm điều kiện của tham số để đa thức tổng/hiệu nhận một số cho trước làm nghiệm
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a3 = random.choice([2, 3, 4])
        x0 = random.choice([-2, -1, 1, 2])
        b2 = random.choice([2, 3, 4, 5])
        a1 = random.choice([3, 4, 5, 6])
        a0 = random.choice([-5, -4, -3])
        b0 = random.choice([6, 7, 8, 9])

        # A(x) = a3*x^3 - 2m*x^2 + a1*x + a0
        # B(x) = -a3*x^3 + b2*x^2 - (m - 2)*x + b0
        # C(x) = A(x) + B(x) = (b2 - 2m)x^2 + (a1 - m + 2)x + (a0 + b0)
        # C(x0) = (b2 - 2m)*x0^2 + (a1 + 2 - m)*x0 + (a0 + b0) = 0
        # => m*(2*x0^2 + x0) = b2*x0^2 + (a1 + 2)*x0 + a0 + b0
        denom = 2 * (x0**2) + x0
        numer = b2 * (x0**2) + (a1 + 2) * x0 + a0 + b0
        m_frac = Fraction(numer, denom)
        m_str = str(m_frac.numerator) if m_frac.denominator == 1 else '\\dfrac{%s}{%s}' % (m_frac.numerator, m_frac.denominator)
        if m_frac.denominator != 1 and m_frac.numerator < 0:
            m_str = '-\\dfrac{%s}{%s}' % (abs(m_frac.numerator), m_frac.denominator)

        noidungcauhoi = ('''Cho hai đa thức $A(x) = %sx^{3} - 2mx^{2} + %sx %s$ và $B(x) = -%sx^{3} + %sx^{2} - (m - 2)x + %s$.\\\\*
        Tìm giá trị của tham số $m$ để đa thức $C(x) = A(x) + B(x)$ nhận $x = %s$ làm nghiệm.''' % (
            a3, a1, a0, a3, b2, b0, x0
        ))

        c0_sum = a0 + b0
        a1_plus_2 = a1 + 2
        const_val = b2 * (x0**2) + a1_plus_2 * x0 + c0_sum
        loigiai = ('''Ta tính đa thức $C(x) = A(x) + B(x)$:\\\\*
        $C(x) = (%sx^{3} - 2mx^{2} + %sx %s) + (-%sx^{3} + %sx^{2} - (m - 2)x + %s)$\\\\*
        $= (%s - %s)x^{3} + (%s - 2m)x^{2} + (%s - m + 2)x + (%s + %s)$\\\\*
        $= (%s - 2m)x^{2} + (%s - m)x + %s$.\\\\*
        Vì $C(x)$ nhận $x = %s$ làm nghiệm nên $C(%s) = 0$. Thay $x = %s$ vào $C(x)$, ta được:\\\\*
        $(%s - 2m) \\cdot (%s)^{2} + (%s - m) \\cdot (%s) + %s = 0$\\\\*
        $%s - %sm = 0 \\Rightarrow m = %s$.''' % (
            a3, a1, a0, a3, b2, b0,
            a3, a3, b2, a1, a0, b0,
            b2, a1_plus_2, c0_sum,
            x0, x0, x0,
            b2, x0, a1_plus_2, x0, c0_sum,
            const_val, denom, m_str
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

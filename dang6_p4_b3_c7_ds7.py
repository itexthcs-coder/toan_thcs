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

def bt_dang6_p4_b3_c7_ds7(self):
    # Dạng 6: Tìm giá trị nguyên của biến để giá trị của đa thức tổng/hiệu đạt giá trị nhỏ nhất
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        c3 = random.choice([2, 3, 4])
        f2 = random.choice([3, 4, 5, 6])
        a = random.choice([2, 3, 4])
        g2 = f2 - a
        c1 = random.choice([-5, -4, -3, 3, 4])
        f0 = random.choice([2, 3, 4, 5])
        g0 = random.choice([-6, -5, -4, -3])
        c = f0 - g0

        str_F = fmt_poly({3: c3, 2: f2, 1: c1, 0: f0})
        str_G = fmt_poly({3: c3, 2: g2, 1: c1, 0: g0})
        str_K = fmt_poly({2: a, 0: c})

        noidungcauhoi = ('''Cho hai đa thức $F(x) = %s$ và $G(x) = %s$.\\\\*
        a) Tính $K(x) = F(x) - G(x)$.\\\\*
        b) Tìm giá trị nhỏ nhất của đa thức $K(x)$ và giá trị của $x$ tương ứng.''' % (str_F, str_G))

        loigiai = ('''\\begin{enumEX}[a)]{1}
        \\item Ta có:\\\\*
        $K(x) = F(x) - G(x) = (%s) - (%s)$\\\\*
        $= (%s - %s)x^{3} + (%s - %s)x^{2} + (%s - (%s))x + (%s - (%s))$\\\\*
        $= %s$.
        \\item Vì $x^{2} \\ge 0$ với mọi $x$ nên $%sx^{2} \\ge 0$ với mọi $x$.\\\\*
        Cộng hai vế với $%s$, ta được: $K(x) = %s \\ge %s$ với mọi $x$.\\\\*
        Dấu đẳng thức xảy ra khi và chỉ khi $x^{2} = 0 \\Leftrightarrow x = 0$.\\\\*
        Vậy giá trị nhỏ nhất của đa thức $K(x)$ là $%s$, đạt được khi $x = 0$.
        \\end{enumEX}''' % (
            str_F, str_G,
            c3, c3, f2, ('(%s)' % g2 if g2 < 0 else g2), c1, c1, f0, g0,
            str_K, a, c, str_K, c, c
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

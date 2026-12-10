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

def bt_dang1_p4_b3_c7_ds7(self):
    # Dạng 1: Tìm đa thức thỏa mãn hệ thức tổng và hiệu đồng thời (Khử đa thức)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p4 = random.choice([i for i in range(-5, 6) if i != 0])
        p3 = random.choice([i for i in range(-6, 7) if i != 0])
        p2 = random.choice([i for i in range(-6, 7) if i != 0])
        p1 = random.choice([i for i in range(-7, 8) if i != 0])
        p0 = random.choice([i for i in range(-9, 10) if i != 0])

        q4 = random.choice([i for i in range(-4, 5) if i != 0 and i != p4 and i != -p4])
        q3 = random.choice([i for i in range(-6, 7) if i != 0 and i != p3 and i != -p3])
        q2 = random.choice([i for i in range(-6, 7) if i != 0 and i != p2 and i != -p2])
        q1 = random.choice([i for i in range(-7, 8) if i != 0 and i != p1 and i != -p1])
        q0 = random.choice([i for i in range(-9, 10) if i != 0 and i != p0 and i != -p0])

        s4, s3, s2, s1, s0 = p4 + q4, p3 + q3, p2 + q2, p1 + q1, p0 + q0
        d4, d3, d2, d1, d0 = p4 - q4, p3 - q3, p2 - q2, p1 - q1, p0 - q0

        str_S = fmt_poly({4: s4, 3: s3, 2: s2, 1: s1, 0: s0})
        str_D = fmt_poly({4: d4, 3: d3, 2: d2, 1: d1, 0: d0})
        str_2P = fmt_poly({4: 2*p4, 3: 2*p3, 2: 2*p2, 1: 2*p1, 0: 2*p0})
        str_P = fmt_poly({4: p4, 3: p3, 2: p2, 1: p1, 0: p0})
        str_Q = fmt_poly({4: q4, 3: q3, 2: q2, 1: q1, 0: q0})

        val_P = p4 - p3 + p2 - p1 + p0

        noidungcauhoi = ('''Cho hai đa thức $P(x)$ và $Q(x)$ thỏa mãn:\\\\*
        $P(x) + Q(x) = %s$\\\\*
        $P(x) - Q(x) = %s$\\\\*
        a) Tìm hai đa thức $P(x)$ và $Q(x)$.\\\\*
        b) Tính giá trị của đa thức $P(x)$ tại $x = -1$.''' % (str_S, str_D))

        loigiai = ('''\\begin{enumEX}[a)]{1}
        \\item Cộng vế với vế của hai đẳng thức đã cho, ta được:\\\\*
        $[P(x) + Q(x)] + [P(x) - Q(x)] = (%s) + (%s)$\\\\*
        $2P(x) = %s$\\\\*
        Suy ra $P(x) = %s$.\\\\*
        Do đó $Q(x) = (%s) - (%s) = %s$.
        \\item Thay $x = -1$ vào đa thức $P(x)$, ta được:\\\\*
        $P(-1) = (%s) \\cdot (-1)^{4} + (%s) \\cdot (-1)^{3} + (%s) \\cdot (-1)^{2} + (%s) \\cdot (-1) + (%s) = %s$.
        \\end{enumEX}''' % (str_S, str_D, str_2P, str_P, str_S, str_P, str_Q,
                           p4, p3, p2, p1, p0, val_P))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

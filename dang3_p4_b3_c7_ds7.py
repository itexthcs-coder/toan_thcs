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

def bt_dang3_p4_b3_c7_ds7(self):
    # Dạng 3: Biện luận tham số để tổng (hoặc hiệu) hai đa thức có bậc cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k1 = random.choice([2, 3, 4])
        m_val = random.choice([2, 3, 4])
        # (k1*m - k1*m_val)*x^4 - k1*x^4 = (k1*m - k1*(m_val+1))*x^4 -> m = m_val + 1
        m_target = m_val + 1
        c4 = k1 * m_val
        k2 = random.choice([2, 3, 4])
        # (c3 + k2*m - 1)*x^3 = 0 at m = m_target => c3 = 1 - k2*m_target (negative)
        # Better: M has (k1*m - c4)x^4 + (k2*m + 1)x^3, N has -k1*x^4 - c3*x^3
        c3 = k2 * m_target + 1

        n_val = random.choice([2, 3, 4, 5])
        c2 = n_val + 3  # so -n_val - 1 + c2 = 2 != 0

        p1 = random.choice([2, 3, 4, 5])
        q1 = random.choice([-8, -7, -6, -5])
        p0 = random.choice([-6, -5, -4, -3])
        q0 = random.choice([4, 5, 6, 7, 8])

        coef_x2 = -n_val - 1 + c2
        coef_x1 = p1 + q1
        coef_x0 = p0 + q0
        str_sum_final = fmt_poly({2: coef_x2, 1: coef_x1, 0: coef_x0})

        noidungcauhoi = ('''Cho hai đa thức:\\\\*
        $M(x) = (%sm - %s)x^{4} + (%sm + 1)x^{3} - (n + 1)x^{2} + %sx %s$\\\\*
        $N(x) = -%sx^{4} - %sx^{3} + %sx^{2} %sx + %s$\\\\*
        a) Tìm các giá trị của tham số $m, n$ để đa thức $M(x) + N(x)$ là đa thức bậc $2$.\\\\*
        b) Với $m, n$ vừa tìm được, hãy xác định hệ số cao nhất và hệ số tự do của $M(x) + N(x)$.''' % (
            k1, c4, k2, p1, p0,
            k1, c3, c2, q1, q0
        ))

        loigiai = ('''\\begin{enumEX}[a)]{1}
        \\item Ta tính tổng $M(x) + N(x)$ bằng cách nhóm các hạng tử cùng bậc:\\\\*
        $M(x) + N(x) = (%sm - %s - %s)x^{4} + (%sm + 1 - %s)x^{3} + (-n - 1 + %s)x^{2} + (%s %s)x + (%s + %s)$\\\\*
        $= (%sm - %s)x^{4} + (%sm - %s)x^{3} + (%s - n)x^{2} + (%s)x + (%s)$.\\\\*
        Để $M(x) + N(x)$ là đa thức bậc $2$ thì hệ số của $x^{4}$ và $x^{3}$ đều phải bằng $0$, đồng thời hệ số của $x^{2}$ phải khác $0$:\\\\*
        $\\bullet$ $%sm - %s = 0 \\Rightarrow m = %s$\\\\*
        $\\bullet$ $%sm - %s = 0 \\Rightarrow m = %s$ (thỏa mãn đồng thời)\\\\*
        $\\bullet$ $%s - n \\neq 0 \\Rightarrow n \\neq %s$.\\\\*
        Vậy $m = %s$ và $n \\neq %s$.
        \\item Với $m = %s$ và $n \\neq %s$, đa thức tổng là:\\\\*
        $M(x) + N(x) = (%s - n)x^{2} + (%s)x + (%s)$.\\\\*
        Khi đó, hệ số cao nhất của đa thức là $%s - n$ và hệ số tự do của đa thức là $%s$.
        \\end{enumEX}''' % (
            k1, c4, k1, k2, c3, c2, p1, q1, p0, q0,
            k1, k1 * m_target, k2, k2 * m_target, c2 - 1, coef_x1, coef_x0,
            k1, k1 * m_target, m_target,
            k2, k2 * m_target, m_target,
            c2 - 1, c2 - 1,
            m_target, c2 - 1,
            m_target, c2 - 1,
            c2 - 1, coef_x1, coef_x0,
            c2 - 1, coef_x0
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

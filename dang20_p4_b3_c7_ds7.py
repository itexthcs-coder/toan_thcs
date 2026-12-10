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

def bt_dang20_p4_b3_c7_ds7(self):
    # Dạng 20: Bài toán Quản lý chi tiêu - Tích lũy tài chính cá nhân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m_init = random.choice([1200000, 1500000, 1800000])
        m_base = random.choice([100000, 120000, 140000])
        m_step = random.choice([4000, 5000, 6000])

        n_init = random.choice([800000, 900000, 1000000])
        n_base = random.choice([140000, 150000, 160000])

        weeks = random.choice([18, 20, 22])
        total_init = m_init + n_init
        total_base = m_base + n_base
        total_saved = m_step * (weeks**2) + total_base * weeks + total_init

        delta_pc = random.choice([-400000, -300000, 300000, 500000])
        pc_price = total_saved + delta_pc
        enough_str = 'đã đủ' if total_saved >= pc_price else 'chưa đủ'
        surplus_str = 'thừa' if total_saved >= pc_price else 'thiếu'

        noidungcauhoi = ('''Hai anh em Minh và Nam cùng đặt mục tiêu tiết kiệm tiền để mua một bộ máy tính chung.\\\\*
        $\\bullet$ Minh đã có sẵn $%s$ đồng và mỗi tuần tiết kiệm thêm được $(%s + %sx)$ đồng (trong đó $x$ là số tuần đã trôi qua, do Minh nhận thêm việc làm thêm tăng dần theo tuần).\\\\*
        $\\bullet$ Nam đã có sẵn $%s$ đồng và mỗi tuần tiết kiệm đều đặn $%s$ đồng.\\\\*
        a) Viết đa thức $M(x)$ biểu thị tổng số tiền của Minh và đa thức $N(x)$ biểu thị tổng số tiền của Nam sau $x$ tuần ($x \\in \\mathbb{N}^{*}$).\\\\*
        b) Viết đa thức $T(x)$ biểu thị tổng số tiền cả hai anh em tiết kiệm được sau $x$ tuần.\\\\*
        c) Nếu bộ máy tính có giá $%s$ đồng thì sau $%s$ tuần hai anh em đã đủ tiền mua máy tính chưa? Thừa hay thiếu bao nhiêu tiền?''' % (
            fmt_vn_int(m_init), fmt_vn_int(m_base), fmt_vn_int(m_step),
            fmt_vn_int(n_init), fmt_vn_int(n_base),
            fmt_vn_int(pc_price), weeks
        ))

        loigiai = ('''\\begin{enumEX}[a)]{1}
        \\item Sau $x$ tuần, tổng số tiền của Minh là:\\\\*
        $M(x) = %s + x(%s + %sx) = %sx^{2} + %sx + %s$ (đồng).\\\\*
        Sau $x$ tuần, tổng số tiền của Nam là:\\\\*
        $N(x) = %s + %sx = %sx + %s$ (đồng).
        \\item Đa thức biểu thị tổng số tiền cả hai anh em tiết kiệm được sau $x$ tuần là:\\\\*
        $T(x) = M(x) + N(x) = (%sx^{2} + %sx + %s) + (%sx + %s)$\\\\*
        $= %sx^{2} + %sx + %s$ (đồng).
        \\item Thay $x = %s$ vào đa thức $T(x)$, ta được:\\\\*
        $T(%s) = %s \\cdot %s^{2} + %s \\cdot %s + %s = %s$ (đồng).\\\\*
        So sánh với giá bộ máy tính ($%s$ đồng), sau $%s$ tuần hai anh em %s tiền mua máy tính và %s $%s$ đồng.
        \\end{enumEX}''' % (
            fmt_vn_int(m_init), fmt_vn_int(m_base), fmt_vn_int(m_step),
            fmt_vn_int(m_step), fmt_vn_int(m_base), fmt_vn_int(m_init),
            fmt_vn_int(n_init), fmt_vn_int(n_base), fmt_vn_int(n_base), fmt_vn_int(n_init),
            fmt_vn_int(m_step), fmt_vn_int(m_base), fmt_vn_int(m_init), fmt_vn_int(n_base), fmt_vn_int(n_init),
            fmt_vn_int(m_step), fmt_vn_int(total_base), fmt_vn_int(total_init),
            weeks, weeks, fmt_vn_int(m_step), weeks, fmt_vn_int(total_base), weeks, fmt_vn_int(total_init), fmt_vn_int(total_saved),
            fmt_vn_int(pc_price), weeks, enough_str, surplus_str, fmt_vn_int(abs(delta_pc))
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

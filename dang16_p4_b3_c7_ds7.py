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

def bt_dang16_p4_b3_c7_ds7(self):
    # Dạng 16: Bài toán Kinh doanh - Lợi nhuận ròng (Doanh thu trừ Chi phí)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        fixed_cost = random.choice([12000000, 15000000, 18000000, 20000000])
        c_var_a = random.choice([2, 3, 4])
        c_var_b = random.choice([30000, 40000, 50000])
        p_a = c_var_a + random.choice([2, 3, 4])
        p_b = c_var_b + random.choice([40000, 50000, 60000])
        x_prod = random.choice([400, 500, 600])

        l_a = p_a - c_var_a
        l_b = p_b - c_var_b
        profit = l_a * (x_prod**2) + l_b * x_prod - fixed_cost
        status_str = 'lãi' if profit > 0 else 'lỗ'

        noidungcauhoi = ('''Một xưởng sản xuất thủ công mỹ nghệ dự định sản xuất $x$ sản phẩm trong một tháng ($x \\in \\mathbb{N}^{*}$). Bảng dưới đây tóm tắt các khoản chi phí và giá bán dự kiến:
        \\begin{center}
        \\begin{tabular}{|l|c|}
        \\hline
        \\textbf{Khoản mục} & \\textbf{Giá trị (đồng)} \\\\
        \\hline
        Chi phí cố định hàng tháng & $%s$ \\\\
        \\hline
        Chi phí biến đổi cho $1$ sản phẩm & $%sx + %s$ \\\\
        \\hline
        Đơn giá bán $1$ sản phẩm & $%sx + %s$ \\\\
        \\hline
        \\end{tabular}
        \\end{center}
        a) Viết đa thức $C(x)$ biểu thị tổng chi phí sản xuất và đa thức $R(x)$ biểu thị tổng doanh thu trong tháng của xưởng (biết toàn bộ $x$ sản phẩm đều bán hết).\\\\*
        b) Tìm đa thức $L(x) = R(x) - C(x)$ biểu thị lợi nhuận của xưởng trong tháng đó. Hỏi nếu xưởng sản xuất và bán được $%s$ sản phẩm thì %s hay %s bao nhiêu tiền?''' % (
            fmt_vn_int(fixed_cost),
            c_var_a, fmt_vn_int(c_var_b),
            p_a, fmt_vn_int(p_b),
            x_prod, 'lãi', 'lỗ'
        ))

        loigiai = ('''\\begin{enumEX}[a)]{1}
        \\item Tổng chi phí sản xuất $x$ sản phẩm bao gồm chi phí cố định và chi phí biến đổi cho $x$ sản phẩm:\\\\*
        $C(x) = x(%sx + %s) + %s = %sx^{2} + %sx + %s$ (đồng).\\\\*
        Tổng doanh thu khi bán hết $x$ sản phẩm là:\\\\*
        $R(x) = x(%sx + %s) = %sx^{2} + %sx$ (đồng).
        \\item Đa thức biểu thị lợi nhuận của xưởng trong tháng đó là:\\\\*
        $L(x) = R(x) - C(x) = (%sx^{2} + %sx) - (%sx^{2} + %sx + %s)$\\\\*
        $= %sx^{2} + %sx - %s$ (đồng).\\\\*
        Thay $x = %s$ vào đa thức $L(x)$, ta được:\\\\*
        $L(%s) = %s \\cdot %s^{2} + %s \\cdot %s - %s = %s$ (đồng).\\\\*
        Vậy nếu xưởng sản xuất và bán được $%s$ sản phẩm thì xưởng %s $%s$ đồng.
        \\end{enumEX}''' % (
            c_var_a, fmt_vn_int(c_var_b), fmt_vn_int(fixed_cost), c_var_a, fmt_vn_int(c_var_b), fmt_vn_int(fixed_cost),
            p_a, fmt_vn_int(p_b), p_a, fmt_vn_int(p_b),
            p_a, fmt_vn_int(p_b), c_var_a, fmt_vn_int(c_var_b), fmt_vn_int(fixed_cost),
            l_a, fmt_vn_int(l_b), fmt_vn_int(fixed_cost),
            x_prod, x_prod, l_a, x_prod, fmt_vn_int(l_b), x_prod, fmt_vn_int(fixed_cost), fmt_vn_int(profit),
            x_prod, status_str, fmt_vn_int(abs(profit))
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

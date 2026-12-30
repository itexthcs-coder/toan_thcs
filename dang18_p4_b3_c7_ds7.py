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

def bt_dang18_p4_b3_c7_ds7(self):
    # Dạng 18: Bài toán Chuyển động ngược chiều - Khoảng cách hai phương tiện
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Choose clean numbers: vA = 50, delay = 30 min = 0.5h => d0 = 25; vB = 70 => vA+vB = 120; AB = 25 + 120*t_meet
        scenarios = [
            (50, 70, 30, 0.5, 1.75, '8 giờ 45 phút'),
            (40, 60, 30, 0.5, 2.2, '9 giờ 12 phút'),
            (60, 80, 20, Fraction(1, 3), 1.5, '8 giờ 50 phút'),
            (50, 75, 30, 0.5, 1.8, '8 giờ 48 phút')
        ]
        vA, vB, delay_min, delay_h, t_meet, meet_time_str = random.choice(scenarios)
        if delay_min == 20:
            d0 = 20
            delay_h_str = '\\dfrac{1}{3}'
        else:
            d0 = int(vA * delay_h)
            delay_h_str = '0,5'

        v_sum = vA + vB
        AB = int(d0 + v_sum * t_meet)
        rem_dist = AB - d0
        t_meet_str = fmt_num(t_meet)

        noidungcauhoi = ('''Hai bến xe $A$ và $B$ cách nhau $%s\\text{ km}$. Lúc $7\\text{ giờ}$ sáng, một ô tô tải xuất phát từ $A$ đi về $B$ với vận tốc $%s\\text{ km/h}$. Sau đó $%s\\text{ phút}$, một ô tô con xuất phát từ $B$ đi về $A$ với vận tốc $%s\\text{ km/h}$. Gọi $x$ (giờ) là thời gian di chuyển của ô tô con kể từ lúc ô tô con xuất phát cho đến khi hai xe gặp nhau ($x > 0$).\\\\*
        a) Viết đa thức $S_{A}(x)$ biểu thị quãng đường ô tô tải đi được và đa thức $S_{B}(x)$ biểu thị quãng đường ô tô con đi được.\\\\*
        b) Viết đa thức $D(x)$ biểu thị khoảng cách giữa hai xe sau khi ô tô con đi được $x$ giờ (trước khi gặp nhau).\\\\*
        c) Chứng minh rằng $x = %s$ là nghiệm của đa thức $D(x)$ và cho biết hai xe gặp nhau lúc mấy giờ?''' % (
            AB, vA, delay_min, vB, t_meet_str
        ))

        loigiai = ('''\\begin{enumEX}[a)]{1}
        \\item Đổi $%s\\text{ phút} = %s\\text{ giờ}$.\\\\*
        Vì ô tô tải xuất phát trước ô tô con $%s\\text{ giờ}$ nên thời gian ô tô tải đã đi là $\\left(x + %s\\right)\\text{ giờ}$.\\\\*
        Quãng đường ô tô tải đi được là: $S_{A}(x) = %s\\left(x + %s\\right) = %sx + %s$ ($\\text{km}$).\\\\*
        Quãng đường ô tô con đi được là: $S_{B}(x) = %sx$ ($\\text{km}$).
        \\item Trước khi hai xe gặp nhau, khoảng cách giữa hai xe bằng quãng đường $AB$ trừ đi tổng quãng đường hai xe đã đi:\\\\*
        $D(x) = %s - [S_{A}(x) + S_{B}(x)] = %s - (%sx + %s + %sx) = -%sx + %s$ ($\\text{km}$).
        \\item Thay $x = %s$ vào đa thức $D(x)$, ta được:\\\\*
        $D(%s) = -%s \\cdot %s + %s = -%s + %s = 0$.\\\\*
        Vậy $x = %s$ là nghiệm của đa thức $D(x)$.\\\\*
        Nghiệm $x = %s$ cho biết sau $%s\\text{ giờ}$ kể từ lúc ô tô con xuất phát thì khoảng cách giữa hai xe bằng $0$, tức là hai xe gặp nhau.\\\\*
        Thời điểm ô tô con xuất phát là $7\\text{ giờ} + %s\\text{ phút} = 7\\text{ giờ } %s\\text{ phút}$.\\\\*
        Vậy hai xe gặp nhau lúc $%s$.
        \\end{enumEX}''' % (
            delay_min, delay_h_str,
            delay_h_str, delay_h_str,
            vA, delay_h_str, vA, d0,
            vB,
            AB, AB, vA, d0, vB, v_sum, rem_dist,
            t_meet_str, t_meet_str, v_sum, t_meet_str, rem_dist, rem_dist, rem_dist,
            t_meet_str, t_meet_str, t_meet_str,
            delay_min, delay_min, meet_time_str
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

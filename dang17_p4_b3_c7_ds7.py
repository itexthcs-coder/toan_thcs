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

def bt_dang17_p4_b3_c7_ds7(self):
    # Dạng 17: Bài toán Hình học - Thiết kế khuôn viên công viên
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        L_a = random.choice([4, 5])
        L_b = random.choice([12, 15, 18])
        W_a = random.choice([2, 3])
        W_b = random.choice([6, 8, 10])

        sq_b = random.choice([2, 3])
        rc_a = random.choice([2, 3])
        rc_b = random.choice([4, 5, 6])
        x_val = random.choice([8, 10, 12])

        # S_sq = (x + sq_b)^2 = x^2 + 2*sq_b*x + sq_b^2
        # S_rc = x*(rc_a*x + rc_b) = rc_a*x^2 + rc_b*x
        # S1 = (1 + rc_a)*x^2 + (2*sq_b + rc_b)*x + sq_b^2
        s1_2 = 1 + rc_a
        s1_1 = 2 * sq_b + rc_b
        s1_0 = sq_b ** 2

        # S_park = (L_a*x + L_b)*(W_a*x + W_b) = (L_a*W_a)*x^2 + (L_a*W_b + L_b*W_a)*x + L_b*W_b
        sp_2 = L_a * W_a
        sp_1 = L_a * W_b + L_b * W_a
        sp_0 = L_b * W_b

        # S2 = S_park - S1
        s2_2 = sp_2 - s1_2
        s2_1 = sp_1 - s1_1
        s2_0 = sp_0 - s1_0

        ans_area = s2_2 * (x_val**2) + s2_1 * x_val + s2_0

        noidungcauhoi = ('''Một công viên hình chữ nhật có chiều dài là $(%sx + %s)\\text{ m}$ và chiều rộng là $(%sx + %s)\\text{ m}$ (với $x > 0$). Bên trong công viên, người ta xây dựng một đài phun nước hình vuông có cạnh là $(x + %s)\\text{ m}$ và một khu vui chơi trẻ em hình chữ nhật có chiều dài $(%sx + %s)\\text{ m}$, chiều rộng $x\\text{ m}$ (như hình minh họa bên dưới). Phần diện tích còn lại dùng để trồng cỏ và làm lối đi.
        \\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\draw[line width=1pt] (0,0) rectangle (7,4);
        \\draw[line width=1pt] (0.6,1.2) rectangle (2.6,3.2);
        \\node at (1.6,2.2) {Đài phun nước};
        \\node[above] at (1.6,3.2) {$x + %s$};
        \\draw[line width=1pt] (3.4,1.3) rectangle (6.4,3.1);
        \\node at (4.9,2.2) {Khu vui chơi};
        \\node[above] at (4.9,3.1) {$%sx + %s$};
        \\node[right] at (6.4,2.2) {$x$};
        \\node[above] at (3.5,4) {$%sx + %s$};
        \\node[left] at (0,2) {$%sx + %s$};
        \\end{tikzpicture}
        \\end{center}
        a) Lập đa thức $S_{1}(x)$ biểu thị tổng diện tích của đài phun nước và khu vui chơi trẻ em.\\\\*
        b) Lập đa thức $S_{2}(x)$ biểu thị diện tích phần đất trồng cỏ và làm lối đi.\\\\*
        c) Tính diện tích phần đất trồng cỏ và làm lối đi khi $x = %s$.''' % (
            L_a, L_b, W_a, W_b, sq_b, rc_a, rc_b,
            sq_b, rc_a, rc_b, L_a, L_b, W_a, W_b,
            x_val
        ))

        loigiai = ('''\\begin{enumEX}[a)]{1}
        \\item Diện tích đài phun nước hình vuông là: $(x + %s)^{2} = x^{2} + %sx + %s$ ($\\text{m}^{2}$).\\\\*
        Diện tích khu vui chơi trẻ em hình chữ nhật là: $x(%sx + %s) = %sx^{2} + %sx$ ($\\text{m}^{2}$).\\\\*
        Tổng diện tích của hai công trình là:\\\\*
        $S_{1}(x) = (x^{2} + %sx + %s) + (%sx^{2} + %sx) = %sx^{2} + %sx + %s$ ($\\text{m}^{2}$).
        \\item Diện tích toàn bộ công viên hình chữ nhật là:\\\\*
        $S(x) = (%sx + %s)(%sx + %s) = %sx^{2} + %sx + %s$ ($\\text{m}^{2}$).\\\\*
        Diện tích phần đất trồng cỏ và làm lối đi là:\\\\*
        $S_{2}(x) = S(x) - S_{1}(x) = (%sx^{2} + %sx + %s) - (%sx^{2} + %sx + %s)$\\\\*
        $= %sx^{2} + %sx + %s$ ($\\text{m}^{2}$).
        \\item Thay $x = %s$ vào đa thức $S_{2}(x)$, ta được:\\\\*
        $S_{2}(%s) = %s \\cdot %s^{2} + %s \\cdot %s + %s = %s$ ($\\text{m}^{2}$).
        \\end{enumEX}''' % (
            sq_b, 2*sq_b, sq_b**2,
            rc_a, rc_b, rc_a, rc_b,
            2*sq_b, sq_b**2, rc_a, rc_b, s1_2, s1_1, s1_0,
            L_a, L_b, W_a, W_b, sp_2, sp_1, sp_0,
            sp_2, sp_1, sp_0, s1_2, s1_1, s1_0,
            s2_2, s2_1, s2_0,
            x_val, x_val, s2_2, x_val, s2_1, x_val, s2_0, fmt_vn_int(ans_area)
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

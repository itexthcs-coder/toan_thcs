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

def bt_dang19_p4_b3_c7_ds7(self):
    # Dạng 19: Bài toán Vật lý / Thủy lợi - Điều tiết mực nước hồ chứa
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        v0 = random.choice([10000, 12000, 15000])
        in_a = random.choice([120, 150, 180])
        in_b = random.choice([600, 800, 900])
        out_a = random.choice([40, 50, 60])
        out_b = random.choice([1000, 1200, 1500])
        t_val = random.choice([4, 5, 6])

        diff_a = in_a - out_a
        diff_b = in_b - out_b  # negative
        abs_diff_b = abs(diff_b)
        v_t = v0 + diff_a * (t_val**2) + diff_b * t_val
        delta_v = v_t - v0
        change_word = 'tăng lên' if delta_v > 0 else 'giảm đi'

        noidungcauhoi = ('''Một hồ chứa thủy lợi ban đầu đang có lượng nước là $%s\\text{ m}^{3}$. Để phục vụ tưới tiêu và phát điện trong $x$ giờ ($x > 0$), người ta mở đồng thời hai hệ thống:\\\\*
        $\\bullet$ Cống cấp nước từ thượng nguồn chảy vào hồ với lưu lượng $(%sx + %s)\\text{ m}^{3}/\\text{giờ}$.\\\\*
        $\\bullet$ Cống xả nước xuống hạ du hoạt động với lưu lượng $(%sx + %s)\\text{ m}^{3}/\\text{giờ}$.\\\\*
        a) Lập đa thức $V_{\\text{vào}}(x)$ biểu thị tổng lượng nước chảy thêm vào hồ và đa thức $V_{\\text{ra}}(x)$ biểu thị tổng lượng nước xả ra khỏi hồ sau $x$ giờ.\\\\*
        b) Lập đa thức $V(x)$ biểu thị lượng nước còn lại trong hồ sau $x$ giờ vận hành cả hai cống.\\\\*
        c) Sau $%s\\text{ giờ}$, lượng nước trong hồ tăng lên hay giảm đi bao nhiêu mét khối so với ban đầu?''' % (
            fmt_vn_int(v0), in_a, fmt_vn_int(in_b), out_a, fmt_vn_int(out_b), t_val
        ))

        loigiai = ('''\\begin{enumEX}[a)]{1}
        \\item Tổng lượng nước chảy thêm vào hồ sau $x$ giờ là:\\\\*
        $V_{\\text{vào}}(x) = x(%sx + %s) = %sx^{2} + %sx$ ($\\text{m}^{3}$).\\\\*
        Tổng lượng nước xả ra khỏi hồ sau $x$ giờ là:\\\\*
        $V_{\\text{ra}}(x) = x(%sx + %s) = %sx^{2} + %sx$ ($\\text{m}^{3}$).
        \\item Lượng nước còn lại trong hồ sau $x$ giờ là:\\\\*
        $V(x) = %s + V_{\\text{vào}}(x) - V_{\\text{ra}}(x)$\\\\*
        $= %s + (%sx^{2} + %sx) - (%sx^{2} + %sx)$\\\\*
        $= %sx^{2} - %sx + %s$ ($\\text{m}^{3}$).
        \\item Thay $x = %s$ vào đa thức $V(x)$, ta được:\\\\*
        $V(%s) = %s \\cdot %s^{2} - %s \\cdot %s + %s = %s$ ($\\text{m}^{3}$).\\\\*
        So với ban đầu ($%s\\text{ m}^{3}$), lượng nước trong hồ %s: $|%s - %s| = %s\\text{ m}^{3}$.
        \\end{enumEX}''' % (
            in_a, fmt_vn_int(in_b), in_a, fmt_vn_int(in_b),
            out_a, fmt_vn_int(out_b), out_a, fmt_vn_int(out_b),
            fmt_vn_int(v0), fmt_vn_int(v0),
            in_a, fmt_vn_int(in_b), out_a, fmt_vn_int(out_b),
            diff_a, fmt_vn_int(abs_diff_b), fmt_vn_int(v0),
            t_val, t_val, diff_a, t_val, fmt_vn_int(abs_diff_b), t_val, fmt_vn_int(v0), fmt_vn_int(v_t),
            fmt_vn_int(v0), change_word, fmt_vn_int(v_t), fmt_vn_int(v0), fmt_vn_int(abs(delta_v))
        ))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

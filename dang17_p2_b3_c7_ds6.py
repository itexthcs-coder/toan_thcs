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


def _fmt_int_sep(n):
    s = str(abs(int(n)))
    if len(s) >= 4:
        parts = []
        while s:
            parts.append(s[-3:])
            s = s[:-3]
        out = '\\,'.join(reversed(parts))
    else:
        out = s
    if n < 0:
        return '-' + out
    return out


def _fmt_dec_exact(val):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    if '.' in s:
        ip, fp = s.split('.')
        return _fmt_int_sep(int(ip)) + ',' + fp if not ip.startswith('-') else '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(s))


def _fmt_dec_fixed(val, places):
    d = val if isinstance(val, Decimal) else Decimal(str(val))
    if places <= 0:
        return _fmt_int_sep(int(d))
    s = format(d, '.%df' % places)
    ip, fp = s.split('.')
    if ip == '-0' and Decimal(s) == 0:
        ip = '0'
    if ip.startswith('-'):
        return '-' + _fmt_int_sep(abs(int(ip))) + ',' + fp
    return _fmt_int_sep(int(ip)) + ',' + fp


def _round_dec(d, q_str):
    q = Decimal(q_str)
    res = abs(d).quantize(q, rounding=ROUND_HALF_UP)
    if d < 0 and res != 0:
        res = -res
    return res


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang17_p2_b3_c7_ds6(self):
    # Dạng 17 (Thực tế + TikZ): Xe chở hàng qua cầu và biển báo giới hạn tải trọng (Vận dụng 2 B30)
    m_empty = randint(11, 14)
    k = randint(8, 11)
    m_box = Decimal(random.choice(['1.2', '1.3', '1.4', '1.6', '1.7']))
    total_cargo = Decimal(k) * m_box
    total_mass = Decimal(m_empty) + total_cargo
    r_cargo_0 = _round_dec(total_cargo, '1')
    r_total_0 = _round_dec(total_mass, '1')
    r_box_0 = _round_dec(m_box, '1')
    est_total = Decimal(m_empty) + Decimal(k) * r_box_0

    limit_bridge = random.choice([25, 26])
    while total_mass == Decimal(limit_bridge):
        limit_bridge += 1
    can_cross = (total_mass <= Decimal(limit_bridge))
    diff_limit = abs(Decimal(limit_bridge) - total_mass)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0) -- (0,1.4);\n'
        '\\draw[line width=1pt] (0,1.9) circle (0.5cm);\n'
        '\\node at (0,1.9) {$%d\\text{T}$};\n'
        '\\draw[line width=1pt] (-1.2,0) -- (4.5,0);\n'
        '\\draw[line width=1pt] (1.3,0.35) rectangle (3.5,1.45);\n'
        '\\draw[line width=1pt] (3.5,0.35) -- (4.1,0.35) -- (4.1,1.0) -- (3.85,1.25) -- (3.5,1.25);\n'
        '\\draw[line width=1pt] (1.8,0.2) circle (0.18cm);\n'
        '\\draw[line width=1pt] (3.7,0.2) circle (0.18cm);\n'
        '\\node at (2.4,0.9) {$%d\\text{ tấn}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (limit_bridge, m_empty)

    noidungcauhoi = ('Một xe hàng có khối lượng khi không chở hàng hóa là $%d$ tấn. Trên xe chở $%d$ thùng hàng, mỗi thùng có khối lượng là $%s$ tấn. Cây cầu phía trước có biển báo chỉ dẫn cho phép các xe có khối lượng không quá $%d$ tấn đi qua (xem hình minh họa). Xét tính đúng, sai của các khẳng định sau:\n%s' % (
        m_empty, k, _fmt_dec_fixed(m_box, 1), limit_bridge, tikz))

    p1 = [
        ('\\True Tổng khối lượng hàng hóa trên xe bằng $%s$ tấn' % _fmt_dec_exact(total_cargo),
         'Đúng. Tổng khối lượng hàng hóa là $%d \\cdot %s = %s$ (tấn).' % (k, _fmt_dec_fixed(m_box, 1), _fmt_dec_exact(total_cargo))),
        ('Tổng khối lượng hàng hóa trên xe bằng $%s$ tấn' % _fmt_dec_exact(total_cargo + Decimal('1.5')),
         'Sai. Khối lượng $%d$ thùng hàng là $%d \\cdot %s = %s$ (tấn).' % (k, k, _fmt_dec_fixed(m_box, 1), _fmt_dec_exact(total_cargo)))
    ]
    p2 = [
        ('\\True Nếu ước lượng bằng cách làm tròn khối lượng mỗi thùng hàng đến hàng đơn vị thì tổng khối lượng cả xe và hàng khoảng $%s$ tấn' % _fmt_dec_fixed(est_total, 0),
         'Đúng. Làm tròn $%s \\approx %s$, nên ước lượng tổng khối lượng là $%d + %d \\cdot %s = %s$ (tấn).' % (_fmt_dec_fixed(m_box, 1), _fmt_dec_fixed(r_box_0, 0), m_empty, k, _fmt_dec_fixed(r_box_0, 0), _fmt_dec_fixed(est_total, 0))),
        ('Làm tròn tổng khối lượng hàng hóa $%s$ tấn đến hàng đơn vị ta được $%s$ tấn' % (_fmt_dec_exact(total_cargo), _fmt_dec_fixed(r_cargo_0 + Decimal('2'), 0)),
         'Sai. Làm tròn $%s$ đến hàng đơn vị ta được $%s$ tấn.' % (_fmt_dec_exact(total_cargo), _fmt_dec_fixed(r_cargo_0, 0)))
    ]
    p3 = [
        ('\\True Khối lượng toàn bộ xe và hàng là $%s$ tấn, làm tròn đến hàng đơn vị được $%s$ tấn' % (_fmt_dec_exact(total_mass), _fmt_dec_fixed(r_total_0, 0)),
         'Đúng. Tổng khối lượng là $%d + %s = %s$ (tấn), làm tròn đến hàng đơn vị được $%s$ tấn.' % (m_empty, _fmt_dec_exact(total_cargo), _fmt_dec_exact(total_mass), _fmt_dec_fixed(r_total_0, 0))),
        ('Khối lượng toàn bộ xe và hàng làm tròn đến hàng đơn vị là $%s$ tấn' % _fmt_dec_fixed(r_total_0 + Decimal('2'), 0),
         'Sai. Tổng khối lượng là $%s$ tấn, làm tròn đến hàng đơn vị phải được $%s$ tấn.' % (_fmt_dec_exact(total_mass), _fmt_dec_fixed(r_total_0, 0)))
    ]
    if can_cross:
        p4 = [
            ('\\True Xe hàng trên được phép đi qua cầu vì khối lượng toàn xe không vượt quá $%d$ tấn' % limit_bridge,
             'Đúng. Vì $%s \\le %d$ nên xe hàng được phép qua cầu (còn cách giới hạn $%s$ tấn).' % (_fmt_dec_exact(total_mass), limit_bridge, _fmt_dec_exact(diff_limit))),
            ('Xe hàng trên không được phép qua cầu vì vượt quá giới hạn $%d$ tấn' % limit_bridge,
             'Sai. Tổng khối lượng xe và hàng là $%s$ tấn $\\le %d$ tấn nên xe vẫn được phép qua cầu.' % (_fmt_dec_exact(total_mass), limit_bridge))
        ]
    else:
        p4 = [
            ('\\True Xe hàng trên không được phép qua cầu vì vượt quá tải trọng cho phép $%s$ tấn' % _fmt_dec_exact(diff_limit),
             'Đúng. Vì $%s > %d$ nên xe không được phép qua cầu và vượt quá $%s - %d = %s$ (tấn).' % (_fmt_dec_exact(total_mass), limit_bridge, _fmt_dec_exact(total_mass), limit_bridge, _fmt_dec_exact(diff_limit))),
            ('Xe hàng trên được phép đi qua cầu vì tổng khối lượng nhỏ hơn $%d$ tấn' % limit_bridge,
             'Sai. Tổng khối lượng của xe và hàng là $%s$ tấn $> %d$ tấn nên không được phép qua cầu.' % (_fmt_dec_exact(total_mass), limit_bridge))
        ]
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])

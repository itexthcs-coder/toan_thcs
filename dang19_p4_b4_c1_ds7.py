# -*- coding: utf-8 -*-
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

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%.10f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, sp.Rational):
        if val.q == 1:
            return str(val.p)
        if val < 0:
            return '-\\dfrac{%s}{%s}' % (abs(val.p), val.q)
        return '\\dfrac{%s}{%s}' % (val.p, val.q)
    return str(val)

def fmt_honso(val):
    p, q = val.p, val.q
    if q == 1:
        return str(p)
    sign = '-' if p < 0 else ''
    ap = abs(p)
    whole = ap // q
    rem = ap % q
    if whole == 0:
        return '%s\\dfrac{%s}{%s}' % (sign, rem, q)
    return '%s%s\\dfrac{%s}{%s}' % (sign, whole, rem, q)

def fmt_paren(s):
    if s.startswith('-'):
        return '\\left(%s\\right)' % s
    return s

def bt_dang19_p4_b4_c1_ds7(self):
    # Dạng 19: Bài toán thực tế quản lý thời gian và lịch trình di chuyển (có sơ đồ TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        gio_xp = random.choice([6, 7, 8])
        phut_xp = random.choice([15, 20, 30])
        t_ab_hon = random.choice([sp.Rational(7, 4), sp.Rational(5, 4), sp.Rational(3, 2)])
        t_nghi_phut = random.choice([15, 20, 25])
        ty_le_bc = random.choice([sp.Rational(4, 5), sp.Rational(2, 3), sp.Rational(3, 5)])

        t_bc_hon = t_ab_hon * ty_le_bc
        t_nghi_gio = sp.Rational(t_nghi_phut, 60)
        tong_gio = t_ab_hon + t_nghi_gio + t_bc_hon

        # Đảm bảo tong_gio đổi ra phút nguyên đẹp
        while (tong_gio * 60).q != 1:
            t_ab_hon = random.choice([sp.Rational(7, 4), sp.Rational(5, 4), sp.Rational(3, 2)])
            ty_le_bc = random.choice([sp.Rational(4, 5), sp.Rational(2, 3), sp.Rational(3, 5)])
            t_bc_hon = t_ab_hon * ty_le_bc
            tong_gio = t_ab_hon + t_nghi_gio + t_bc_hon

        tong_phut_them = int(tong_gio * 60)
        gio_them = tong_phut_them // 60
        phut_them = tong_phut_them % 60

        tong_phut_cuoi = gio_xp * 60 + phut_xp + tong_phut_them
        gio_den = tong_phut_cuoi // 60
        phut_den = tong_phut_cuoi % 60

        noidungcauhoi = ('''Một đoàn tàu hỏa xuất phát từ ga $A$ lúc $%s$ giờ $%s$ phút để đến ga $C$, có dừng nghỉ tại ga $B$ như sơ đồ hành trình dưới đây:\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\coordinate (A) at (0,0);
    \\coordinate (B) at (4,0);
    \\coordinate (C) at (7.5,0);
    \\draw[line width=1pt, ->] (A)--(B);
    \\draw[line width=1pt, ->] (B)--(C);
    \\fill (A) circle (1pt) node[below] {Ga $A$ ($%s$h$%s$)};
    \\fill (B) circle (1pt) node[below] {Ga $B$ (nghỉ $%s$ phút)};
    \\fill (C) circle (1pt) node[below] {Ga $C$};
    \\node[above] at (2,0.1) {$%s$ giờ};
    \\node[above] at (5.75,0.1) {Bằng $%s$ chặng $AB$};
\\end{tikzpicture}
\\end{center}
Biết thời gian tàu chạy từ ga $A$ đến ga $B$ là $%s$ giờ, thời gian tàu dừng đón trả khách tại ga $B$ là $%s$ phút, và thời gian tàu chạy từ ga $B$ đến ga $C$ bằng $%s$ thời gian chạy từ ga $A$ đến ga $B$. Hỏi đoàn tàu sẽ đến ga $C$ lúc mấy giờ mấy phút?'''
                         % (gio_xp, phut_xp, gio_xp, phut_xp, t_nghi_phut,
                            fmt_honso(t_ab_hon), fmt_vn(ty_le_bc),
                            fmt_honso(t_ab_hon), t_nghi_phut, fmt_vn(ty_le_bc)))

        loigiai = ('''Đổi $%s$ phút $= %s$ giờ.\\\\
Thời gian tàu chạy từ ga $B$ đến ga $C$ là:\\\\
$$%s \\cdot %s = %s \\cdot %s = %s \\text{ (giờ)}.$$\\\\
Tổng thời gian kể từ lúc tàu xuất phát ở ga $A$ đến khi tới ga $C$ là:\\\\
$$%s + %s + %s = %s \\text{ (giờ)}.$$\\\\
Đổi $%s$ giờ $= %s$ giờ $%s$ phút.\\\\
Thời điểm đoàn tàu đến ga $C$ là:\\\\
$$%s \\text{ giờ } %s \\text{ phút} + %s \\text{ giờ } %s \\text{ phút} = %s \\text{ giờ } %s \\text{ phút}.$$\\\\
Vậy đoàn tàu đến ga $C$ lúc $%s$ giờ $%s$ phút.'''
                   % (t_nghi_phut, fmt_vn(t_nghi_gio),
                      fmt_honso(t_ab_hon), fmt_vn(ty_le_bc), fmt_vn(t_ab_hon), fmt_vn(ty_le_bc), fmt_vn(t_bc_hon),
                      fmt_vn(t_ab_hon), fmt_vn(t_nghi_gio), fmt_vn(t_bc_hon), fmt_vn(tong_gio),
                      fmt_vn(tong_gio), gio_them, phut_them,
                      gio_xp, phut_xp, gio_them, phut_them, gio_den, phut_den,
                      gio_den, phut_den))

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

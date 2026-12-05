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

def bt_dang17_p4_b4_c1_ds7(self):
    # Dạng 17: Bài toán thực tế pha chế và đo lường ẩm thực (có hình TikZ bình chia vạch)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        tong = random.choice([Decimal('1.8'), Decimal('2.7'), Decimal('3.6')])
        phan_chanh = random.choice([sp.Rational(1, 9), sp.Rational(2, 9)])
        them_mat = random.choice([Decimal('0.05'), Decimal('0.1'), Decimal('0.15')])
        da_rot = random.choice([Decimal('1.0'), Decimal('1.1'), Decimal('1.2')])

        r_tong = sp.Rational(str(tong))
        chanh = r_tong * phan_chanh
        mat = chanh + sp.Rational(str(them_mat))
        nuoc_can = r_tong - (chanh + mat)
        nuoc_them = nuoc_can - sp.Rational(str(da_rot))

        d_chanh = Decimal(str(float(chanh)))
        d_mat = Decimal(str(float(mat)))
        d_nuoc_can = Decimal(str(float(nuoc_can)))
        d_nuoc_them = Decimal(str(float(nuoc_them)))

        noidungcauhoi = ('''Để pha một bình nước chanh mật ong chuẩn vị có dung tích $%s$ lít, chị Lan cần dùng nước cốt chanh, mật ong và nước lọc. Biết lượng nước cốt chanh chiếm $%s$ tổng dung tích bình, lượng mật ong nhiều hơn nước cốt chanh là $%s$ lít, phần còn lại là nước lọc. Nếu chị Lan đã rót sẵn vào bình $%s$ lít nước lọc như hình minh họa thì chị cần rót thêm bao nhiêu lít nước lọc nữa để vừa đủ công thức?\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
    \\draw[line width=1pt] (0,0) -- (2,0) -- (2,3.2) (0,3.2) -- (0,0);
    \\draw[line width=1pt, dashed] (0,2.0) -- (2,2.0);
    \\draw[line width=1pt] (0,2.8) -- (0.3,2.8);
    \\fill (0,2.8) circle (1pt) node[left] {$%s\\text{ lít}$};
    \\fill (0,2.0) circle (1pt) node[left] {$%s\\text{ lít}$};
    \\node[right] at (2.1,1.0) {Nước đã rót sẵn};
    \\node[above] at (1,3.2) {Bình pha chế};
\\end{tikzpicture}
\\end{center}'''
                         % (fmt_vn(tong), fmt_vn(phan_chanh), fmt_vn(them_mat), fmt_vn(da_rot),
                            fmt_vn(tong), fmt_vn(da_rot)))

        loigiai = ('''Lượng nước cốt chanh cần dùng là:\\\\
$$%s \\cdot %s = %s \\text{ (lít)}.$$\\\\
Lượng mật ong cần dùng là:\\\\
$$%s + %s = %s \\text{ (lít)}.$$\\\\
Tổng lượng nước lọc cần dùng theo công thức là:\\\\
$$%s - \\left(%s + %s\\right) = %s - %s = %s \\text{ (lít)}.$$\\\\
Lượng nước lọc chị Lan cần rót thêm vào bình là:\\\\
$$%s - %s = %s \\text{ (lít)}.$$\\\\
Vậy chị Lan cần rót thêm $%s$ lít nước lọc nữa.'''
                   % (fmt_vn(tong), fmt_vn(phan_chanh), fmt_vn(d_chanh),
                      fmt_vn(d_chanh), fmt_vn(them_mat), fmt_vn(d_mat),
                      fmt_vn(tong), fmt_vn(d_chanh), fmt_vn(d_mat), fmt_vn(tong), fmt_vn(d_chanh + d_mat), fmt_vn(d_nuoc_can),
                      fmt_vn(d_nuoc_can), fmt_vn(da_rot), fmt_vn(d_nuoc_them),
                      fmt_vn(d_nuoc_them)))

    content = ('\\begin{minipage}{\\textwidth}\n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n'
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

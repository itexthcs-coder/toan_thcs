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


def _fmt_dec_int_p10(num, pow10):
    sign = '-' if num < 0 else ''
    a = abs(num)
    d = 10 ** pow10
    ip = a // d
    fp = a % d
    if fp == 0:
        return '%s%s' % (sign, ip)
    fp_str = str(fp).zfill(pow10).rstrip('0')
    if not fp_str:
        return '%s%s' % (sign, ip)
    return '%s%s,%s' % (sign, ip, fp_str)

def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang16_p3_b1_c7_ds6(self):
    # Dạng 16 (Thực tế): Bảng nhiệt độ các đỉnh núi/trạm khí tượng, tìm nhiệt độ lạnh nhất hoặc ấm thứ hai (len<=4)
    t_pd = -random.choice([42, 48, 54, 62])    # /10
    t_sp = -random.choice([25, 31, 36])        # /10
    t_mc = -random.choice([18, 22])            # /10
    t_dn = -random.choice([65, 74, 83])        # /10 (coldest)
    # Wait make one in fraction form! e.g. t_dn = -(n_dn)/10
    vals = [('Đỉnh Fansipan', t_dn), ('Pha Đin', t_pd), ('Sa Pa', t_sp), ('Mộc Châu', t_mc)]
    # Check distinctness:
    assert len({v for _, v in vals}) == 4
    sorted_v = sorted(vals, key=lambda x: x[1])
    mode = random.choice(['coldest', 'second_warm'])
    if mode == 'coldest':
        ans_v = sorted_v[0][1]
        ask = 'nhiệt độ thấp nhất (lạnh nhất)'
    else:
        ans_v = sorted_v[-2][1]
        ask = 'nhiệt độ cao thứ nhì'
    kq_str = _fmt_dec_int_p10(ans_v, 1) # '-8,3' or '-2,5' -> len 4!

    noidungcauhoi = ('Nhiệt độ đo được lúc 6 giờ sáng tại bốn điểm du lịch vùng núi cao là: %s ($%s^\\circ\\text{C}$), %s ($\\left(\\dfrac{%s}{10}\\right)^\\circ\\text{C}$), %s ($%s^\\circ\\text{C}$) và %s ($%s^\\circ\\text{C}$). Hỏi %s trong bốn điểm trên là bao nhiêu độ C?' % (
        'Pha Đin', _fmt_dec_int_p10(t_pd, 1),
        'Đỉnh Fansipan', t_dn,
        'Sa Pa', _fmt_dec_int_p10(t_sp, 1),
        'Mộc Châu', _fmt_dec_int_p10(t_mc, 1),
        ask
    ))
    loigiai = (
        'Đổi $\\dfrac{%s}{10} = %s$.\\\\'
        'Sắp xếp nhiệt độ từ thấp đến cao: $%s^\\circ\\text{C} < %s^\\circ\\text{C} < %s^\\circ\\text{C} < %s^\\circ\\text{C}$.\\\\'
        'Vậy %s là $%s^\\circ\\text{C}$ (ghi đáp án: $%s$).'
    ) % (t_dn, _fmt_dec_int_p10(t_dn, 1),
         _fmt_dec_int_p10(sorted_v[0][1], 1), _fmt_dec_int_p10(sorted_v[1][1], 1),
         _fmt_dec_int_p10(sorted_v[2][1], 1), _fmt_dec_int_p10(sorted_v[3][1], 1),
         ask, kq_str, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

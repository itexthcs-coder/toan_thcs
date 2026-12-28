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

def bt_dang19_p3_b1_c7_ds6(self):
    # Dạng 19 (Thực tế): Thành tích chạy 100m chênh lệch so với chuẩn (âm là nhanh hơn chuẩn, dương là chậm hơn chuẩn)
    # 4 runners: A = -k/10 (-0,9 or -0,8), B = -n/20 (-0,65 or -0,55), C = -0,45, D = +0,35
    kA = random.choice([8, 9])              # -0,8 or -0,9 (fastest!)
    nB = random.choice([11, 13, 15])        # /20 -> -0,55, -0,65, -0,75 (second fastest!)
    vC = -random.choice([35, 42, 48])       # -0,35 .. -0,48
    vD = random.choice([25, 35, 45])        # +0,25 .. +0,45

    sA = _fmt_dec_int_p10(-kA, 1)
    sB = _fmt_dec_int_p10(-nB * 5, 2)
    sB_opp = sB[1:] # '0,65' -> len 4!
    sC = _fmt_dec_int_p10(vC, 2)
    sD = _fmt_dec_int_p10(vD, 2)

    mode = random.choice(['fastest', 'opp_second'])
    if mode == 'fastest':
        kq_str = sA # '-0,9' -> len 4!
        ask = 'độ chênh lệch (tính bằng giây dưới dạng số thập phân) của vận động viên chạy nhanh nhất là bao nhiêu'
        end_lg = 'Người chạy nhanh nhất (chênh lệch âm nhỏ nhất) là Minh với $%s$ giây.' % sA
    else:
        kq_str = sB_opp # '0,65' -> len 4!
        ask = 'số đối của độ chênh lệch (tính bằng giây) của vận động viên chạy nhanh thứ nhì là bao nhiêu'
        end_lg = 'Người chạy nhanh thứ nhì là Nam với độ chênh lệch $%s$ giây; số đối của $%s$ là $%s$.' % (sB, sB, sB_opp)

    noidungcauhoi = ('Trong cuộc thi chạy $100\\text{ m}$, ban tổ chức ghi lại độ chênh lệch thời gian của bốn vận động viên so với chuẩn (số âm biểu thị chạy nhanh hơn chuẩn, số dương biểu thị chạy chậm hơn chuẩn): Minh đạt $\\dfrac{-%s}{10}\\text{ s}$; Nam đạt $\\dfrac{-%s}{20}\\text{ s}$; Hùng đạt $%s\\text{ s}$ và Tuấn đạt $+%s\\text{ s}$. Hỏi %s?' % (
        kA, nB, sC, sD, ask
    ))
    loigiai = (
        'Đổi sang số thập phân: Minh đạt $\\dfrac{-%s}{10} = %s\\text{ s}$; Nam đạt $\\dfrac{-%s}{20} = %s\\text{ s}$.\\\\'
        'Sắp xếp thời gian chênh lệch từ nhanh nhất đến chậm nhất: $%s < %s < %s < %s$.\\\\'
        '%s'
    ) % (kA, sA, nB, sB, sA, sB, sC, sD, end_lg)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

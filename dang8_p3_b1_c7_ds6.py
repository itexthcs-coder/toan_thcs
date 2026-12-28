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

def bt_dang8_p3_b1_c7_ds6(self):
    # Dạng 8: Tìm chữ số x duy nhất thỏa mãn đồng thời hai bất đẳng thức số thập phân âm
    p = random.choice([4, 5, 7, 9])
    q = random.choice([2, 3, 6, 8])
    x_ans = random.choice([2, 3, 4, 5, 6, 7])
    d_lo = x_ans - 1
    d_hi = x_ans + 1
    # Cond 1: -p,3x > -p,3 d_hi -> x < d_hi (i.e. x <= x_ans)
    # Wait: use -p,x2 > -p,d_hi 1 -> p,x2 < p,d_hi 1 -> x <= d_hi (NO! if x=d_hi, p,d_hi 2 > p,d_hi 1 fails! So x < d_hi -> x <= x_ans!)
    # Cond 2: -q,x5 < -q,d_lo 8 -> q,x5 > q,d_lo 8 -> if x=d_lo, q,d_lo 5 < q,d_lo 8 fails! So x > d_lo -> x >= x_ans!
    # Therefore ONLY x = x_ans satisfies both!
    kq_str = str(x_ans)

    noidungcauhoi = ('Tìm chữ số $x$ ($0 \\le x \\le 9$) thỏa mãn đồng thời hai bất đẳng thức $-%s,x2 > -%s,%s1$ và $-%s,x5 < -%s,%s8$.' % (
        p, p, d_hi, q, q, d_lo
    ))
    loigiai = (
        'Từ $-%s,x2 > -%s,%s1$ suy ra $%s,x2 < %s,%s1$, nên $x < %s$ (vì nếu $x = %s$ thì $%s,%s2 > %s,%s1$).\\\\'
        'Từ $-%s,x5 < -%s,%s8$ suy ra $%s,x5 > %s,%s8$, nên $x > %s$ (vì nếu $x = %s$ thì $%s,%s5 < %s,%s8$).\\\\'
        'Vậy $%s < x < %s$, suy ra chữ số cần tìm là $x = %s$.'
    ) % (p, p, d_hi, p, p, d_hi, d_hi, d_hi, p, d_hi, p, d_hi,
         q, q, d_lo, q, q, d_lo, d_lo, d_lo, q, d_lo, q, d_lo,
         d_lo, d_hi, x_ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

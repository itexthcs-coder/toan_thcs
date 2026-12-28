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


def _fmt_frac(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

def _fmt_int_op(n):
    if n < 0:
        return '(%s)' % n
    return str(n)

def _frac_to_p3_str(f):
    f = Fraction(f)
    if f.denominator == 1:
        if -999 <= f.numerator <= 9999:
            return str(f.numerator)
        return None
    d = f.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d != 1:
        return None
    dec = Decimal(f.numerator) / Decimal(f.denominator)
    s = format(dec.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    s_vi = s.replace('.', ',')
    if len(s_vi) > 4:
        return None
    val = float(f)
    if not (-9.9 <= val <= 9.99):
        return None
    return s_vi

def bt_dang19_p3_b5_c6_ds6(self):
    # Dạng 19 (Ứng dụng): Bác nông dân bán cà chua hai buổi (mở rộng Bài 6.47)
    while True:
        f1 = Fraction(random.choice([1, 2]), random.choice([4, 5, 6]))
        f2_of_rem = Fraction(random.choice([1, 2, 3]), random.choice([3, 4, 5]))
        f_sold = f1 + (1 - f1) * f2_of_rem
        total_kg = f_sold.denominator * random.choice([3, 4, 5, 6])
        if 30 <= total_kg <= 250 and f_sold < 1:
            sold_kg = int(total_kg * f_sold)
            break

    kq_str = str(total_kg)
    rem1 = 1 - f1
    f2 = rem1 * f2_of_rem
    noidungcauhoi = ('Một bác nông dân mang một sọt cà chua ra chợ bán. Buổi sáng bác bán được $%s$ số cà chua; buổi chiều bác bán được $%s$ số cà chua còn lại sau buổi sáng. Biết tổng số cà chua đã bán trong cả ngày là $%s\\text{ kg}$. Hỏi bác nông dân đã mang tất cả bao nhiêu kilôgam cà chua ra chợ bán?' % (
        _fmt_frac(f1), _fmt_frac(f2_of_rem), sold_kg
    ))
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    loigiai = (
        'Số cà chua còn lại sau buổi sáng chiếm: $1 - %s = %s$ (tổng số cà chua).\\\\'
        'Buổi chiều bác bán được: $%s \\cdot %s = %s$ (tổng số cà chua).\\\\'
        'Tổng số cà chua bán được cả ngày chiếm: $%s + %s = %s$ (tổng số cà chua).\\\\'
        'Tổng số cà chua bác nông dân mang ra chợ là: $%s : %s = %s$ ($\\text{kg}$).'
    ) % (
        _fmt_frac(f1), _fmt_frac(rem1),
        _fmt_frac(rem1), _fmt_frac(f2_of_rem), _fmt_frac(f2),
        _fmt_frac(f1), _fmt_frac(f2), _fmt_frac(f_sold),
        sold_kg, _fmt_frac(f_sold), kq_str
    )

    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

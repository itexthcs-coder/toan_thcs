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


def bt_dang14_p3_b2_c6_ds6(self):
    # Dạng 14: Sắp xếp 5 số (phân số âm, dương, hỗn số) và viết số đứng giữa (trung vị) sang số thập phân
    while True:
        neg1 = Fraction(-random.choice([5, 7, 9]), random.choice([4, 6, 8]))
        neg2 = Fraction(-random.choice([1, 2, 3]), random.choice([5, 7, 9]))
        mid_b = random.choice([4, 5, 10, 20])
        mid_q = random.choice([0, 1, 2, 3])
        mid_r = random.choice([i for i in range(1, mid_b) if math.gcd(i, mid_b) == 1])
        mid_f = Fraction(mid_q * mid_b + mid_r, mid_b)
        big1 = mid_f + Fraction(1, random.choice([2, 3]))
        big2 = big1 + Fraction(random.randint(1, 3), random.choice([4, 5]))
        if (neg1 < neg2 < Fraction(0) and neg2 < mid_f < big1 < big2
                and neg1.denominator > 1 and neg2.denominator > 1
                and big1.denominator > 1 and big2.denominator > 1):
            dec_val = Decimal(mid_f.numerator) / Decimal(mid_f.denominator)
            s = format(dec_val.normalize(), 'f')
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            kq_str = s.replace('.', ',')
            if len(kq_str) <= 4 and float(mid_f) < 10:
                break

    def fmt_fixed(fr, as_mix):
        if as_mix and fr > 1:
            return '%s\\dfrac{%s}{%s}' % (fr.numerator // fr.denominator, fr.numerator % fr.denominator, fr.denominator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    s_n1 = fmt_fixed(neg1, False)
    s_n2 = fmt_fixed(neg2, False)
    s_mid = fmt_fixed(mid_f, mid_q >= 1)
    s_b1 = fmt_fixed(big1, True)
    s_b2 = fmt_fixed(big2, True)

    all_s = [s_n1, s_n2, s_mid, s_b1, s_b2]
    random.shuffle(all_s)
    order_dir = random.choice(['tăng dần', 'giảm dần'])
    ordered = [s_n1, s_n2, s_mid, s_b1, s_b2] if order_dir == 'tăng dần' else [s_b2, s_b1, s_mid, s_n2, s_n1]
    sym_o = '<' if order_dir == 'tăng dần' else '>'

    noidungcauhoi = ('''Sắp xếp các số $%s$ theo thứ tự %s. Số đứng ở vị trí chính giữa (thứ ba) viết dưới dạng số thập phân (dùng dấu phẩy) bằng bao nhiêu?''' % ('; '.join(all_s), order_dir))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''So sánh các số âm, phân số dương và hỗn số (đưa về phân số hoặc so sánh qua $0$ và phần nguyên), ta sắp xếp theo thứ tự %s là:\\\\
$%s$.\\\\
Số đứng ở vị trí chính giữa (thứ ba) là $%s$.\\\\
Viết dưới dạng số thập phân: $%s = %s$.\\\\
Vậy đáp án là $%s$.'''
               % (order_dir,
                  (' %s ' % sym_o).join(ordered),
                  s_mid,
                  s_mid, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

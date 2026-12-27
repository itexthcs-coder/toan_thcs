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


def bt_dang17_p3_b2_c6_ds6(self):
    # Dạng 17: Bảng kích thước 4 mẫu thanh gỗ (phân số khác mẫu), tìm thanh dài/ngắn nhất viết dạng thập phân
    pool = [
        (3, 4), (7, 10), (9, 10), (13, 20), (17, 20), (19, 20),
        (18, 25), (21, 25), (23, 25), (41, 50), (47, 50), (3, 5), (4, 5)
    ]
    q_base = random.choice([0, 1, 2])
    while True:
        picks = random.sample(pool, 4)
        fr_picks = [Fraction(q_base * b + a, b) for a, b in picks]
        if len(set(fr_picks)) == 4:
            break

    mc = 1
    for fr in fr_picks:
        mc = math.lcm(mc, fr.denominator)

    ask_type = random.choice(['dài nhất', 'ngắn nhất'])
    indexed = list(enumerate(fr_picks))
    sorted_idx = sorted(indexed, key=lambda item: item[1])
    target_idx, target_fr = sorted_idx[-1] if ask_type == 'dài nhất' else sorted_idx[0]
    names = ['Thanh I', 'Thanh II', 'Thanh III', 'Thanh IV']

    dec_val = Decimal(target_fr.numerator) / Decimal(target_fr.denominator)
    s = format(dec_val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    kq_str = s.replace('.', ',')

    cells_str = ' & '.join(['$\\dfrac{%s}{%s}$' % (fr.numerator, fr.denominator) for fr in fr_picks])
    conv_str = '; '.join([
        '$\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (fr.numerator, fr.denominator, fr.numerator * (mc // fr.denominator), mc)
        for fr in fr_picks
    ])

    noidungcauhoi = ('''Bảng sau ghi lại chiều dài (đơn vị: mét) của bốn thanh gỗ cùng loại:\\\\
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|}
\\hline
\\textbf{Mẫu thanh gỗ} & Thanh I & Thanh II & Thanh III & Thanh IV \\\\
\\hline
\\textbf{Chiều dài (m)} & %s \\\\
\\hline
\\end{tabular}
\\end{center}
Thanh gỗ %s có chiều dài viết dưới dạng số thập phân (dùng dấu phẩy) là bao nhiêu mét?''' % (cells_str, ask_type))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Quy đồng bốn phân số về mẫu số chung nhỏ nhất $%s$:\\\\
%s.\\\\
So sánh các tử số sau quy đồng, ta thấy %s là thanh %s với chiều dài $\\dfrac{%s}{%s}\\text{ m}$.\\\\
Đổi sang số thập phân: $\\dfrac{%s}{%s} = %s\\text{ (m)}$.\\\\
Vậy đáp án là $%s$.'''
               % (mc, conv_str, names[target_idx], ask_type,
                  target_fr.numerator, target_fr.denominator,
                  target_fr.numerator, target_fr.denominator, kq_str, kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

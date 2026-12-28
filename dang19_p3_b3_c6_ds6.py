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


def bt_dang19_p3_b3_c6_ds6(self):
    # Dạng 19: Bài toán thực tế thay đổi mực nước trong hồ chứa (cộng trừ phân số -> thập phân, TikZ)
    while True:
        b1, b2, b3 = random.sample([4, 5, 10, 20], 3)
        h0 = Fraction(random.randint(2 * b1 + 1, 5 * b1), b1)
        up = Fraction(random.randint(1, 2 * b2), b2)
        down = Fraction(random.randint(1, 2 * b3), b3)
        h_end = h0 + up - down
        dec_val = Decimal(h_end.numerator) / Decimal(h_end.denominator)
        s = format(dec_val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        kq_str = s.replace('.', ',')
        if h0.denominator > 1 and up.denominator > 1 and down.denominator > 1 and h_end > 1 and h_end.denominator > 1 and len(kq_str) <= 4 and float(h_end) <= 9.99:
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!15] (0,0) rectangle (4.2,1.1);\n'
        '\\draw[line width=1.1pt] (0,2.4)--(0,0)--(4.2,0)--(4.2,2.4);\n'
        '\\draw[line width=0.8pt, dashed] (0,1.1)--(4.2,1.1);\n'
        '\\draw[->, line width=1pt] (4.7,0.4)--(4.7,1.9);\n'
        '\\node[right] at (4.85,1.6) {Dâng thêm $\\dfrac{%s}{%s}\\text{ m}$};\n'
        '\\node[right] at (4.85,0.8) {Hạ xuống $\\dfrac{%s}{%s}\\text{ m}$};\n'
        '\\node at (2.1,0.55) {Mực ban đầu: $\\dfrac{%s}{%s}\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (up.numerator, up.denominator, down.numerator, down.denominator, h0.numerator, h0.denominator)
    )

    noidungcauhoi = ('''Mực nước trong một hồ chứa ban đầu ở độ cao $\\dfrac{%s}{%s}\\text{ m}$. Buổi sáng do trời mưa nên mực nước dâng lên thêm $\\dfrac{%s}{%s}\\text{ m}$, đến buổi chiều do mở cống xả nước nên mực nước hạ xuống $\\dfrac{%s}{%s}\\text{ m}$ (như hình minh họa).\\\\
%s
Cuối ngày, mực nước trong hồ ở độ cao bao nhiêu mét (viết dưới dạng số thập phân dùng dấu phẩy)?''' % (h0.numerator, h0.denominator, up.numerator, up.denominator, down.numerator, down.denominator, tikz))
    dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    loigiai = ('''Độ cao mực nước trong hồ vào cuối ngày là:\\\\
$\\dfrac{%s}{%s} + \\dfrac{%s}{%s} - \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s\\text{ (m)}$.\\\\
Vậy đáp án là $%s$.''' % (
        h0.numerator, h0.denominator, up.numerator, up.denominator, down.numerator, down.denominator,
        h_end.numerator, h_end.denominator, kq_str, kq_str
    ))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

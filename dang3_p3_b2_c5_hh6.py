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

def bt_dang3_p3_b2_c5_hh6(self):
    # Dạng 3: Tìm chu vi hình thang cân trong lục giác đều qua tổng chu vi 6 tam giác đều quanh tâm O (TikZ)
    a_x2 = random.choice([3, 4, 5, 6, 7, 8, 9, 10, 12])
    a_dec = Decimal(a_x2) / Decimal(2)
    p_all = 9 * a_x2  # 18 * a
    # Chu vi hinh thang can ABCD = 5 * a -> muon ket qua thuoc [-9,9; 9,99] hoac nguyen
    mode = random.choice(['perim', 'diag_sum'])
    if mode == 'perim':
        if a_x2 % 2 != 0 and (5 * a_x2) >= 20:
            a_x2 = random.choice([2, 3, 4, 6, 8, 10, 12])
            a_dec = Decimal(a_x2) / Decimal(2)
            p_all = 9 * a_x2
        ans_dec = Decimal(5) * a_dec
    else:
        a_x2 = random.choice([3, 4, 5, 6, 7, 8, 10])
        a_dec = Decimal(a_x2) / Decimal(2)
        p_all = 9 * a_x2
        ans_dec = Decimal(6) * a_dec  # 3 duong cheo chinh = 6a (luon nguyen!)

    def fmt(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    a_str = fmt(a_dec)
    p_all_str = str(p_all)
    kq_str = fmt(ans_dec)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\foreach \\i/\\lbl/\\pos in {1/B/above right, 2/A/above left, 3/F/left, 4/E/below left, 5/D/below right, 6/C/right}{\n'
        '  \\coordinate (\\lbl) at (\\i*60:1.7);\n'
        '}\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(D) (B)--(E) (C)--(F);\n'
        '\\fill (0,0) circle (1.2pt) node[below=2pt] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\fill (F) circle (1pt) node[left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if mode == 'perim':
        noidungcauhoi = (
            'Cho hình lục giác đều $ABCDEF$ có tâm đối xứng $O$ là giao điểm của ba đường chéo chính $AD, BE, CF$ chia lục giác thành $6$ tam giác đều bằng nhau (như hình vẽ). Biết tổng chu vi của cả $6$ tam giác đều nhỏ bằng $%s\\text{ cm}$. Chu vi hình thang cân $ABCD$ bằng bao nhiêu xăng-ti-mét?\n%s'
            % (p_all_str, tikz)
        )
        loigiai = (
            'Tổng chu vi của $6$ tam giác đều bằng nhau là $%s\\text{ cm}$, nên chu vi mỗi tam giác đều nhỏ là $\\dfrac{%s}{6} = %s\\text{ (cm)}$.\\\\'
            'Độ dài mỗi cạnh của tam giác đều (cũng là cạnh lục giác đều) là: $a = \\dfrac{%s}{3} = %s\\text{ (cm)}$.\\\\'
            'Hình thang cân $ABCD$ có $AB = BC = CD = %s\\text{ cm}$ và đáy lớn $AD = 2 \\cdot %s = %s\\text{ cm}$.\\\\'
            'Chu vi hình thang cân $ABCD$ là: $3 \\cdot %s + %s = %s\\text{ (cm)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (p_all_str, p_all_str, fmt(Decimal(3) * a_dec), fmt(Decimal(3) * a_dec), a_str, a_str, a_str, fmt(Decimal(2) * a_dec), a_str, fmt(Decimal(2) * a_dec), kq_str, kq_str)
        )
    else:
        noidungcauhoi = (
            'Cho hình lục giác đều $ABCDEF$ có tâm đối xứng $O$ là giao điểm của ba đường chéo chính $AD, BE, CF$ chia lục giác thành $6$ tam giác đều bằng nhau (như hình vẽ). Biết tổng chu vi của cả $6$ tam giác đều nhỏ bằng $%s\\text{ cm}$. Tổng độ dài ba đường chéo chính $AD + BE + CF$ bằng bao nhiêu xăng-ti-mét?\n%s'
            % (p_all_str, tikz)
        )
        loigiai = (
            'Tổng chu vi của $6$ tam giác đều bằng nhau là $%s\\text{ cm}$, nên chu vi mỗi tam giác đều là $\\dfrac{%s}{6} = %s\\text{ (cm)}$.\\\\'
            'Độ dài mỗi cạnh lục giác đều là: $a = \\dfrac{%s}{3} = %s\\text{ (cm)}$.\\\\'
            'Qua tâm đối xứng $O$, mỗi đường chéo chính có độ dài $2a = 2 \\cdot %s = %s\\text{ (cm)}$.\\\\'
            'Tổng độ dài ba đường chéo chính là: $3 \\cdot %s = %s\\text{ (cm)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (p_all_str, p_all_str, fmt(Decimal(3) * a_dec), fmt(Decimal(3) * a_dec), a_str, a_str, fmt(Decimal(2) * a_dec), fmt(Decimal(2) * a_dec), kq_str, kq_str)
        )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

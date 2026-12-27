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

def bt_dang18_p3_b2_c5_hh6(self):
    # Dạng 18: Bài toán thực tế hàn khung cửa sổ đồng tâm hình lục giác đều, tính tổng chiều dài thép (TikZ)
    a_d = random.choice([Decimal('0.3'), Decimal('0.4'), Decimal('0.5'), Decimal('0.6')])
    b_d = random.choice([Decimal('0.1'), Decimal('0.15'), Decimal('0.2'), Decimal('0.25')])
    while b_d >= a_d - Decimal('0.05'):
        b_d = Decimal('0.15')

    # Tong chieu dai = 6*a + 6*b + 3*(2*a) = 12*a + 6*b
    total_d = Decimal(12) * a_d + Decimal(6) * b_d

    def fmt(d):
        s = format(d.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    a_str = fmt(a_d)
    b_str = fmt(b_d)
    kq_str = fmt(total_d)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\foreach \\i in {1,...,6}{\n'
        '  \\coordinate (P\\i) at (\\i*60:1.9);\n'
        '  \\coordinate (Q\\i) at (\\i*60:0.95);\n'
        '}\n'
        '\\draw[line width=1.2pt] (P1)--(P2)--(P3)--(P4)--(P5)--(P6)--cycle;\n'
        '\\draw[line width=1pt] (Q1)--(Q2)--(Q3)--(Q4)--(Q5)--(Q6)--cycle;\n'
        '\\draw[line width=1pt] (P1)--(P4) (P2)--(P5) (P3)--(P6);\n'
        '\\fill (0,0) circle (1.3pt) node[below=2pt] {$O$};\n'
        '\\draw[<->, thin] (-0.95,1.92)--(0.95,1.92) node[midway, above] {$%s\\text{ m}$};\n'
        '\\node[fill=white, inner sep=1pt] at (0,1.2) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a_str, b_str)
    )

    noidungcauhoi = (
        'Một bác thợ sắt gia công một khung cửa sổ thoáng khí nhận tâm $O$ làm tâm đối xứng. Khung gồm một lục giác đều lớn cạnh $%s\\text{ m}$, một lục giác đều nhỏ đồng tâm cạnh $%s\\text{ m}$ và $3$ thanh thép thẳng nối các cặp đỉnh đối diện đi qua tâm $O$ của lục giác đều lớn (như hình vẽ). Tổng chiều dài các thanh thép cần dùng để làm xong khung cửa sổ đó là bao nhiêu mét (bỏ qua phần hao hụt ở các mối hàn)?\n%s'
        % (a_str, b_str, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    diag = Decimal(2) * a_d
    loigiai = (
        'Chu vi khung lục giác đều lớn là: $6 \\cdot %s = %s\\text{ (m)}$.\\\\'
        'Chu vi khung lục giác đều nhỏ là: $6 \\cdot %s = %s\\text{ (m)}$.\\\\'
        'Vì $O$ là tâm đối xứng của lục giác đều lớn nên mỗi thanh nối hai đỉnh đối diện qua $O$ là một đường chéo chính, có độ dài gấp đôi cạnh lục giác đều lớn: $2 \\cdot %s = %s\\text{ (m)}$.\\\\'
        'Tổng chiều dài $3$ thanh chéo là: $3 \\cdot %s = %s\\text{ (m)}$.\\\\'
        'Tổng chiều dài thép cần dùng là: $%s + %s + %s = %s\\text{ (m)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (a_str, fmt(Decimal(6) * a_d), b_str, fmt(Decimal(6) * b_d), a_str, fmt(diag), fmt(diag), fmt(Decimal(6) * a_d), fmt(Decimal(6) * a_d), fmt(Decimal(6) * b_d), fmt(Decimal(6) * a_d), kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

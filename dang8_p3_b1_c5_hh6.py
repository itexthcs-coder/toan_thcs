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

def bt_dang8_p3_b1_c5_hh6(self):
    # Dạng 8: Tính diện tích hình vuông nối trung điểm liên tiếp hai bước (tính đối xứng trục, TikZ)
    # S_ABCD = s (chon chia het cho 4 hoac cho so nguyen -> S_EFGH = s/4 trong [1.5..9.75] hoac so nguyen)
    s_gcd = random.choice([6, 9, 10, 14, 18, 22, 26, 30, 34, 38, 12, 16, 20, 24, 32, 36])
    # De neu thap phan thi <= 9,99: 38/4 = 9.5, 30/4 = 7.5, 22/4 = 5.5, 14/4 = 3.5, 10/4 = 2.5, 6/4 = 1.5!
    d_val = Decimal(s_gcd) / Decimal(4)
    def fmt(d):
        st = format(d.normalize(), 'f')
        if '.' in st:
            st = st.rstrip('0').rstrip('.')
        return st.replace('.', ',')
    kq_str = fmt(d_val)
    s_mnpq = fmt(Decimal(s_gcd) / Decimal(2))

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-1.8,1.8);\n'
        '\\coordinate (B) at (1.8,1.8);\n'
        '\\coordinate (C) at (1.8,-1.8);\n'
        '\\coordinate (D) at (-1.8,-1.8);\n'
        '\\coordinate (M) at (0,1.8);\n'
        '\\coordinate (N) at (1.8,0);\n'
        '\\coordinate (P) at (0,-1.8);\n'
        '\\coordinate (Q) at (-1.8,0);\n'
        '\\coordinate (E) at (0.9,0.9);\n'
        '\\coordinate (F) at (0.9,-0.9);\n'
        '\\coordinate (G) at (-0.9,-0.9);\n'
        '\\coordinate (H) at (-0.9,0.9);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.9pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\fill[black!15] (E)--(F)--(G)--(H)--cycle;\n'
        '\\draw[line width=1pt] (E)--(F)--(G)--(H)--cycle;\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (Q) circle (1pt) node[left] {$Q$};\n'
        '\\fill (E) circle (1pt) node[above right] {$E$};\n'
        '\\fill (F) circle (1pt) node[below right] {$F$};\n'
        '\\fill (G) circle (1pt) node[below left] {$G$};\n'
        '\\fill (H) circle (1pt) node[above left] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình vuông $ABCD$ có diện tích bằng $%s\\text{ cm}^2$. Nối trung điểm $M, N, P, Q$ của bốn cạnh hình vuông $ABCD$ để được hình vuông $MNPQ$; tiếp tục nối trung điểm $E, F, G, H$ của bốn cạnh hình vuông $MNPQ$ để được hình vuông $EFGH$ (phần tô xám như hình vẽ). Biết cả ba hình vuông đều có chung $4$ trục đối xứng. Diện tích hình vuông $EFGH$ bằng bao nhiêu xăng-ti-mét vuông?\n%s'
        % (s_gcd, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Khi gấp bốn góc của hình vuông $ABCD$ theo các cạnh của $MNPQ$, bốn tam giác ở góc chồng khít vào trong và lấp đầy hình vuông $MNPQ$. Do đó diện tích hình vuông $MNPQ$ bằng một nửa diện tích hình vuông $ABCD$:\\\\'
        '$S_{MNPQ} = \\dfrac{%s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Tương tự, diện tích hình vuông $EFGH$ bằng một nửa diện tích hình vuông $MNPQ$:\\\\'
        '$S_{EFGH} = \\dfrac{%s}{2} = %s\\text{ (cm}^2\\text{)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (s_gcd, s_mnpq, s_mnpq, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

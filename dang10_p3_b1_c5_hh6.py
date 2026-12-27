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

def bt_dang10_p3_b1_c5_hh6(self):
    # Dạng 10: Tìm độ dài đường chéo chính lục giác đều từ tổng độ dài cạnh và ba trục đối xứng (TikZ)
    # 6 canh (moi canh a) + 3 duong cheo chinh (moi duong 2a) = 12a.
    # Chon a = 1.5, 2, 2.5, 3, 3.5, 4, 4.5 (a <= 4.5 -> 2a <= 9)
    a_x2 = random.choice([3, 4, 5, 6, 7, 8, 9])
    tong_L = 6 * a_x2
    a_dec = Decimal(a_x2) / Decimal(2)
    cheo_chinh = a_x2  # 2 * a
    hoi = random.choice(['canh', 'cheo'])

    def fmt(d):
        st = format(d.normalize(), 'f')
        if '.' in st:
            st = st.rstrip('0').rstrip('.')
        return st.replace('.', ',')

    a_str = fmt(a_dec)
    if hoi == 'canh':
        kq_str = a_str
        cau_hoi = 'Độ dài mỗi cạnh của hình lục giác đều $ABCDEF$ bằng bao nhiêu xăng-ti-mét?'
        giai_cuoi = 'Vậy cạnh hình lục giác đều dài $%s\\text{ cm}$ và đáp án là $%s$.' % (kq_str, kq_str)
    else:
        kq_str = str(cheo_chinh)
        cau_hoi = 'Độ dài mỗi đường chéo chính của hình lục giác đều $ABCDEF$ bằng bao nhiêu xăng-ti-mét?'
        giai_cuoi = 'Độ dài mỗi đường chéo chính bằng $2 \\cdot %s = %s\\text{ (cm)}$.\\\\Vậy đáp án là $%s$.' % (a_str, kq_str, kq_str)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (120:1.6);\n'
        '\\coordinate (B) at (60:1.6);\n'
        '\\coordinate (C) at (0:1.6);\n'
        '\\coordinate (D) at (-60:1.6);\n'
        '\\coordinate (E) at (-120:1.6);\n'
        '\\coordinate (F) at (180:1.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=0.9pt, dashed] (A)--(D) (B)--(E) (C)--(F);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\fill (F) circle (1pt) node[left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình lục giác đều $ABCDEF$ có ba đường chéo chính là $AD, BE, CF$ cũng là ba trục đối xứng của nó (như hình vẽ). Biết tổng độ dài của $6$ cạnh hình lục giác đều và $3$ đường chéo chính $AD, BE, CF$ bằng $%s\\text{ cm}$. %s\n%s'
        % (tong_L, cau_hoi, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Gọi độ dài cạnh của hình lục giác đều là $a$ (cm). Khi đó mỗi đường chéo chính có độ dài bằng $2a$ (cm).\\\\'
        'Tổng độ dài của $6$ cạnh và $3$ đường chéo chính bằng: $6a + 3 \\cdot 2a = 12a$ (cm).\\\\'
        'Theo đề bài, $12a = %s$, suy ra $a = %s : 12 = %s\\text{ (cm)}$.\\\\'
        '%s'
        % (tong_L, tong_L, a_str, giai_cuoi)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

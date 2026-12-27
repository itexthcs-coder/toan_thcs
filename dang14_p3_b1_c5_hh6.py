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

def bt_dang14_p3_b1_c5_hh6(self):
    # Dạng 14: Hình thang cân ghép từ ba tam giác đều bằng nhau có trục đối xứng (TikZ)
    a_x2 = random.choice([3, 5, 7, 9])  # a = 1.5, 2.5, 3.5, 4.5
    a_dec = Decimal(a_x2) / Decimal(2)
    cv_dec = Decimal(5) * a_dec
    hoi = random.choice(['canh', 'day_lon'])

    def fmt(d):
        st = format(d.normalize(), 'f')
        if '.' in st:
            st = st.rstrip('0').rstrip('.')
        return st.replace('.', ',')

    a_str = fmt(a_dec)
    cv_str = fmt(cv_dec)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (E) at (1.8,0);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (A) at (0.9,1.56);\n'
        '\\coordinate (B) at (2.7,1.56);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.9pt] (A)--(E)--(B);\n'
        '\\draw[line width=0.9pt, dashed] (1.8,-0.3)--(1.8,2.0) node[above] {$d$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if hoi == 'canh':
        kq_str = a_str
        cau_hoi = 'Độ dài mỗi cạnh của ba tam giác đều ban đầu bằng bao nhiêu xăng-ti-mét?'
        giai_cuoi = 'Độ dài cạnh mỗi tam giác đều là: $%s : 5 = %s\\text{ (cm)}$.\\\\Vậy đáp án là $%s$.' % (cv_str, kq_str, kq_str)
    else:
        day_lon = a_x2  # 2 * a
        kq_str = str(day_lon)
        cau_hoi = 'Độ dài đáy lớn $CD$ của hình thang cân $ABCD$ bằng bao nhiêu xăng-ti-mét?'
        giai_cuoi = 'Cạnh mỗi tam giác đều dài $%s : 5 = %s\\text{ (cm)}$, suy ra đáy lớn $CD = 2 \\cdot %s = %s\\text{ (cm)}$.\\\\Vậy đáp án là $%s$.' % (cv_str, a_str, a_str, kq_str, kq_str)

    noidungcauhoi = (
        'Ghép ba tam giác đều bằng nhau $ADE, BAE, EBC$ như hình vẽ để tạo thành hình thang cân $ABCD$ có trục đối xứng $d$ đi qua đỉnh $E$ và trung điểm của $AB$. Biết chu vi của hình thang cân $ABCD$ bằng $%s\\text{ cm}$. %s\n%s'
        % (cv_str, cau_hoi, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Gọi độ dài cạnh của mỗi tam giác đều là $a$ (cm). Theo hình vẽ và tính đối xứng trục $d$, viền ngoài hình thang cân $ABCD$ gồm $5$ đoạn bằng $a$ là $AB, BC, CE, ED, DA$.\\\\'
        'Suy ra chu vi hình thang cân $ABCD$ bằng $5a$ (cm).\\\\'
        'Theo đề bài, $5a = %s$.\\\\'
        '%s'
        % (cv_str, giai_cuoi)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

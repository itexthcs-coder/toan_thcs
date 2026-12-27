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

def bt_dang19_p3_b1_c5_hh6(self):
    # Dạng 19: Bài toán thực tế làm cánh diều tứ giác có trục đối xứng (TikZ)
    # AB = AD = a (dm), BC = CD = b (dm), a in {2.5, 3.5, 4.5}, b in {5.5, 6.5, 7.5, 8.5, 9.5}
    a_x2 = random.choice([5, 6, 7, 8, 9])  # 2.5..4.5 dm
    hieu_x2 = random.choice([4, 6, 8])     # b - a = 2, 3, 4 dm -> b <= 8.5 dm!
    b_x2 = a_x2 + hieu_x2
    cv_dm = a_x2 + b_x2  # 2*(a + b)

    def fmt(d):
        st = format(d.normalize(), 'f')
        if '.' in st:
            st = st.rstrip('0').rstrip('.')
        return st.replace('.', ',')

    a_str = fmt(Decimal(a_x2) / Decimal(2))
    b_str = fmt(Decimal(b_x2) / Decimal(2))
    kq_str = b_str

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.2);\n'
        '\\coordinate (B) at (-1.5,1.0);\n'
        '\\coordinate (C) at (0,-1.6);\n'
        '\\coordinate (D) at (1.5,1.0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.9pt, dashed] (0,-1.9)--(0,2.5) node[above] {$d$};\n'
        '\\draw[line width=0.7pt] (B)--(D);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below left] {$C$};\n'
        '\\fill (D) circle (1pt) node[right] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Bạn Minh làm một chiếc diều hình tứ giác $ABCD$ nhận thanh xương thẳng đứng $d$ chứa đường chéo $AC$ làm trục đối xứng (như hình vẽ). Biết tổng độ dài thanh viền xung quanh bốn cạnh của chiếc diều là $%s\\text{ dm}$ và cạnh $AB = %s\\text{ dm}$. Độ dài cạnh $BC$ bằng bao nhiêu đề-xi-mét?\n%s'
        % (cv_dm, a_str, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    loigiai = (
        'Khi gấp chiếc diều theo trục đối xứng $AC$, cạnh $AB$ chồng khít lên cạnh $AD$ và cạnh $BC$ chồng khít lên cạnh $DC$.\\\\'
        'Suy ra $AD = AB = %s\\text{ dm}$ và $DC = BC$.\\\\'
        'Tổng độ dài hai cạnh $BC$ và $DC$ là: $%s - 2 \\cdot %s = %s\\text{ (dm)}$.\\\\'
        'Độ dài cạnh $BC$ là: $%s : 2 = %s\\text{ (dm)}$.\\\\'
        'Vậy đáp án là $%s$.'
        % (a_str, cv_dm, a_str, b_x2, b_x2, kq_str, kq_str)
    )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

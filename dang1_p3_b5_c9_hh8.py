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


def bt_dang1_p3_b5_c9_hh8(self):
    # Dạng 1: Tính độ dài đoạn thẳng song song với hai đáy của hình thang
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        m = random.randint(1, 3)
        n = random.randint(1, 3)
        tong = m + n
        k = random.randint(2, 5)
        ab = random.randint(3, 10)
        cd = ab + k * tong
        mn = (n * ab + m * cd) // tong
        
        hinhve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (5,0);\n'
            '\\coordinate (A) at (1.2,2.8);\n'
            '\\coordinate (B) at (3.8,2.8);\n'
            '\\coordinate (M) at ($(A)!0.38!(D)$);\n'
            '\\coordinate (N) at ($(B)!0.38!(C)$);\n'
            '\\coordinate (I) at (intersection of A--C and M--N);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (M)--(N);\n'
            '\\draw[line width=1pt, dashed] (A)--(C);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (M) circle (1pt) node[left] {$M$};\n'
            '\\fill (N) circle (1pt) node[right] {$N$};\n'
            '\\fill (I) circle (1pt) node[above right] {$I$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        
        noidungcauhoi = (
            '''Cho hình thang $ABCD$ ($AB // CD$) có $AB = %s\\text{ cm}$, $CD = %s\\text{ cm}$. Một đường thẳng song song với hai đáy cắt cạnh $AD$ và $BC$ lần lượt tại $M$ và $N$ sao cho $\\dfrac{AM}{MD} = \\dfrac{%s}{%s}$. Tính độ dài đoạn thẳng $MN$ (đơn vị: cm).%s'''
            % (ab, cd, m, n, hinhve)
        )
        
        loigiai = (
            '''Gọi $I$ là giao điểm của đường chéo $AC$ và đoạn thẳng $MN$.\\
Vì $\\dfrac{AM}{MD} = \\dfrac{%s}{%s}$ nên $\\dfrac{AM}{AD} = \\dfrac{%s}{%s + %s} = \\dfrac{%s}{%s}$ và $\\dfrac{CI}{CA} = \\dfrac{MD}{AD} = \\dfrac{%s}{%s}$.\\
Xét tam giác $ADC$ có $MI // CD$ nên $\\triangle AMI \\backsim \\triangle ADC$, suy ra $\\dfrac{MI}{CD} = \\dfrac{AM}{AD} = \\dfrac{%s}{%s}$, do đó $MI = \\dfrac{%s}{%s} \\cdot %s = %s\\text{ (cm)}$.\\
Xét tam giác $CAB$ có $IN // AB$ nên $\\triangle CIN \\backsim \\triangle CAB$, suy ra $\\dfrac{IN}{AB} = \\dfrac{CI}{CA} = \\dfrac{%s}{%s}$, do đó $IN = \\dfrac{%s}{%s} \\cdot %s = %s\\text{ (cm)}$.\\
Vậy độ dài đoạn thẳng $MN$ là $MN = MI + IN = %s + %s = %s\\text{ (cm)}$.'''
            % (m, n, m, m, n, m, tong, n, tong,
               m, tong, m, tong, cd, (m * cd) // tong,
               n, tong, n, tong, ab, (n * ab) // tong,
               (m * cd) // tong, (n * ab) // tong, mn)
        )
        
        dapan = '\\shortans[0]{$%s$}\n' % str(mn)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content

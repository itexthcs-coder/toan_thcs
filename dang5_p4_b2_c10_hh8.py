# -*- coding: utf-8 -*-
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

# Dạng 5: Tính thể tích hình chóp tứ giác đều gấp từ hình khai triển chữ thập
def bt_dang5_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Tấm bìa vuông cạnh L, hình vuông đáy cạnh a ở tâm và song song với cạnh tấm bìa
        # Khi đó khoảng cách từ tâm đến đỉnh tam giác bên là L/2, khoảng cách từ tâm đến cạnh đáy là a/2
        # => Trung đoạn d = L/2 - a/2 = (L - a)/2
        # Để d > a/2 (tức h^2 = d^2 - (a/2)^2 > 0), cần L > 2a
        a = random.choice([6, 8, 10, 12])
        L = random.choice([2*a + 8, 2*a + 12, 2*a + 16])
        d = (L - a) // 2
        half_a = a // 2
        h_sq = d**2 - half_a**2
        S_day = a**2
        V_val = Decimal(str(S_day * math.sqrt(h_sq) / 3)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        str_V = str(V_val).replace('.', ',')
        
        noidungcauhoi = ('''Từ một tấm bìa hình vuông có cạnh bằng $%s\\text{ cm}$, người ta cắt bỏ ở bốn góc bốn tam giác cân bằng nhau để phần còn lại là hình khai triển của một hình chóp tứ giác đều có cạnh đáy bằng $%s\\text{ cm}$ (hình vuông đáy đặt ở chính giữa và có các cạnh song song với cạnh tấm bìa ban đầu). Tính thể tích của hình chóp tứ giác đều gấp được (làm tròn kết quả đến hàng phần mười).
\\begin{center}
\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (-1,-1);
\\coordinate (B) at (1,-1);
\\coordinate (C) at (1,1);
\\coordinate (D) at (-1,1);
\\coordinate (S1) at (0,-3);
\\coordinate (S2) at (3,0);
\\coordinate (S3) at (0,3);
\\coordinate (S4) at (-3,0);
\\draw[line width=1pt] (A)--(S1)--(B)--(S2)--(C)--(S3)--(D)--(S4)--cycle;
\\draw[line width=1pt, dashed] (A)--(B)--(C)--(D)--cycle;
\\fill (A) circle (1pt);
\\fill (B) circle (1pt);
\\fill (C) circle (1pt);
\\fill (D) circle (1pt);
\\fill (S1) circle (1pt);
\\fill (S2) circle (1pt);
\\fill (S3) circle (1pt);
\\fill (S4) circle (1pt);
\\end{tikzpicture}
\\end{center}'''
                         % (L, a))
        
        loigiai = ('''Quan sát hình khai triển của hình chóp tứ giác đều đặt trong tấm bìa hình vuông cạnh $%s\\text{ cm}$:\\
- Khoảng cách từ tâm hình vuông đáy đến mỗi cạnh của tấm bìa ban đầu bằng một nửa cạnh tấm bìa và bằng $\\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
- Khoảng cách từ tâm hình vuông đáy đến mỗi cạnh của hình vuông đáy bằng một nửa cạnh đáy và bằng $\\dfrac{%s}{2} = %s\\text{ (cm)}$.\\
- Do đó, chiều cao của mỗi tam giác mặt bên (chính là trung đoạn $d$ của hình chóp) là:\\
$d = %s - %s = %s\\text{ (cm)}$.\\
- Khi gấp thành hình chóp tứ giác đều, ta có tam giác vuông tạo bởi chiều cao $h$, nửa cạnh đáy $\\dfrac{a}{2} = %s\\text{ cm}$ và trung đoạn $d = %s\\text{ cm}$.\\
- Áp dụng định lí Pythagore, ta tính được chiều cao $h$ của hình chóp là:\\
$h = \\sqrt{d^2 - \\left(\\dfrac{a}{2}\\right)^2} = \\sqrt{%s^2 - %s^2} = \\sqrt{%s - %s} = \\sqrt{%s}\\text{ (cm)}$.\\
- Diện tích mặt đáy của hình chóp là $S = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Thể tích của hình chóp tứ giác đều gấp được là:\\
$V = \\dfrac{1}{3} S \\cdot h = \\dfrac{1}{3} \\cdot %s \\cdot \\sqrt{%s} \\approx %s\\text{ (cm}^3\\text{)}$.\\
Vậy thể tích của hình chóp tứ giác đều gấp được khoảng $%s\\text{ cm}^3$.'''
                   % (L, L, L//2, a, half_a, L//2, half_a, d, half_a, d, d, half_a, d**2, half_a**2, h_sq, a, S_day, S_day, h_sq, str_V, str_V))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

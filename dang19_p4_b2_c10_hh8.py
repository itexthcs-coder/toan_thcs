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

# Dạng 19 (Thực tế): Tính khối lượng phần đá bị đục bỏ khi điêu khắc khối lập phương thành tháp
def bt_dang19_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a = random.choice([30, 36, 42])
        h_de = a // 3
        h_chop = a - h_de
        D_da = Decimal('2.7')
        
        V_lap_phuong = a**3
        S_day = a**2
        V_de = S_day * h_de
        V_chop = (S_day * h_chop) // 3
        V_tac_pham = V_de + V_chop
        V_bo_di = V_lap_phuong - V_tac_pham
        m_gam = Decimal(str(V_bo_di)) * D_da
        m_kg = m_gam / Decimal('1000')
        
        def fmt(val):
            s = format(val, 'f')
            if '.' in s:
                s = s.rstrip('0').rstrip('.')
            return s.replace('.', ',')
            
        str_D = fmt(D_da)
        str_mg = fmt(m_gam)
        str_mkg = fmt(m_kg)
        
        noidungcauhoi = ('''Một nghệ nhân điêu khắc sử dụng một khối đá cẩm thạch hình lập phương có cạnh $%s\\text{ cm}$ để tạc thành một tác phẩm gồm phần đế hình hộp chữ nhật cao $%s\\text{ cm}$ (giữ nguyên tiết diện vuông cạnh $%s\\text{ cm}$) và phần thân trên là một hình chóp tứ giác đều cao $%s\\text{ cm}$ có đáy trùng với mặt trên của phần đế. Biết khối lượng riêng của đá cẩm thạch là $%s\\text{ g/cm}^3$. Tính khối lượng (theo đơn vị $\\text{kg}$) của phần đá vụn đã bị đục bỏ đi.
\\begin{center}
\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (-1.4,-1.2);
\\coordinate (C) at (2.6,-1.2);
\\coordinate (D) at (4.0,0);
\\coordinate (A1) at (0,2.2);
\\coordinate (B1) at (-1.4,1.0);
\\coordinate (C1) at (2.6,1.0);
\\coordinate (D1) at (4.0,2.2);
\\coordinate (O1) at ($(A1)!0.5!(C1)$);
\\coordinate (S) at ($(O1)+(0,2.6)$);
\\draw[line width=1pt] (B)--(C)--(D)--(D1)--(C1)--(B1)--cycle (C)--(C1) (S)--(B1) (S)--(C1) (S)--(D1);
\\draw[line width=1pt, dashed] (B)--(A)--(D) (A)--(A1) (B1)--(A1)--(D1) (S)--(A1) (S)--(O1) (A1)--(C1) (B1)--(D1);
\\fill (A) circle (1pt);
\\fill (B) circle (1pt);
\\fill (C) circle (1pt);
\\fill (D) circle (1pt);
\\fill (A1) circle (1pt);
\\fill (B1) circle (1pt);
\\fill (C1) circle (1pt);
\\fill (D1) circle (1pt);
\\fill (S) circle (1pt) node[above] {$S$};
\\end{tikzpicture}
\\end{center}'''
                         % (a, h_de, a, h_chop, str_D))
        
        loigiai = ('''- Thể tích của khối đá hình lập phương ban đầu là:\\
$V_{\\text{lập phương}} = %s^3 = %s\\text{ (cm}^3\\text{)}$.\\
- Diện tích tiết diện hình vuông chung của phần đế và đáy hình chóp là:\\
$S = %s^2 = %s\\text{ (cm}^2\\text{)}$.\\
- Thể tích phần đế hình hộp chữ nhật là:\\
$V_{\\text{đế}} = S \\cdot h_{\\text{đế}} = %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
- Thể tích phần thân trên hình chóp tứ giác đều là:\\
$V_{\\text{chóp}} = \\dfrac{1}{3} S \\cdot h_{\\text{chóp}} = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ (cm}^3\\text{)}$.\\
- Tổng thể tích của tác phẩm sau khi điêu khắc xong là:\\
$V_{\\text{tác phẩm}} = V_{\\text{đế}} + V_{\\text{chóp}} = %s + %s = %s\\text{ (cm}^3\\text{)}$.\\
- Thể tích của phần đá vụn đã bị đục bỏ đi là:\\
$V_{\\text{bỏ đi}} = V_{\\text{lập phương}} - V_{\\text{tác phẩm}} = %s - %s = %s\\text{ (cm}^3\\text{)}$.\\
- Khối lượng của phần đá vụn bị đục bỏ đi là:\\
$m = V_{\\text{bỏ đi}} \\cdot D = %s \\cdot %s = %s\\text{ (g)} = %s\\text{ (kg)}$.\\
Vậy khối lượng phần đá vụn đã bị đục bỏ đi là $%s\\text{ kg}$.'''
                   % (a, V_lap_phuong, a, S_day, S_day, h_de, V_de, S_day, h_chop, V_chop, V_de, V_chop, V_tac_pham, V_lap_phuong, V_tac_pham, V_bo_di, V_bo_di, str_D, str_mg, str_mkg, str_mkg))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

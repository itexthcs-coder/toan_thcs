# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang18_p4_b3_c2_ds7(self):
    # Dạng 18: Ứng dụng số thực âm, dương và giá trị tuyệt đối trong đo đạc độ cao địa lí
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        sub_num = randint(1105, 1955)
        while sub_num % 10 == 0:
            sub_num = randint(1105, 1955)
        plane_num = randint(3105, 4855)
        while plane_num % 10 == 0:
            plane_num = randint(3105, 4855)
            
        sub_dec = Decimal(sub_num) / Decimal(10)
        plane_dec = Decimal(plane_num) / Decimal(10)
        total_dec = sub_dec + plane_dec
        
        def fmt_d(dec_val):
            return str(dec_val).replace('.', ',')
            
        sub_s = fmt_d(sub_dec)
        plane_s = fmt_d(plane_dec)
        total_s = fmt_d(total_dec)
        
        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,-1.5);
\\coordinate (O) at (0,0);
\\coordinate (B) at (0,2.2);
\\draw[line width=1pt, dashed] (-2.2,0)--(2.2,0) node[right] {Mực nước biển ($0\\text{ m}$)};
\\draw[line width=1pt, <->] (0,-1.5)--(0,2.2);
\\fill (A) circle (1pt) node[left] {Tàu ngầm ($-%s\\text{ m}$)};
\\fill (O) circle (1pt) node[above left] {$O$};
\\fill (B) circle (1pt) node[left] {Trực thăng ($%s\\text{ m}$)};
\\end{tikzpicture}
\\end{center}''' % (sub_s, plane_s))
        
        noidungcauhoi = ('''Lấy mực nước biển làm gốc $0\\text{ m}$. Một tàu ngầm đang lặn ở độ cao $-%s\\text{ m}$, phía trên tàu ngầm theo phương thẳng đứng có một máy bay trực thăng đang bay ở độ cao $%s\\text{ m}$ (minh họa như hình vẽ).\\\\
a) Tính khoảng cách từ tàu ngầm và từ máy bay trực thăng đến mực nước biển.\\\\
b) Tính khoảng cách thẳng đứng giữa tàu ngầm và máy bay trực thăng.
%s'''
                         % (sub_s, plane_s, tikz_code))
                         
        loigiai = ('''\\begin{enumEX}[a)]{1}
\\item Khoảng cách từ một vị trí đến mực nước biển (gốc $0\\text{ m}$) chính là giá trị tuyệt đối của số thực biểu diễn độ cao của vị trí đó:\\\\
- Khoảng cách từ tàu ngầm đến mực nước biển là: $|- %s| = %s\\text{ (m)}$.\\\\
- Khoảng cách từ máy bay trực thăng đến mực nước biển là: $|%s| = %s\\text{ (m)}$.
\\item Vì tàu ngầm nằm dưới mực nước biển và máy bay trực thăng nằm trên mực nước biển theo phương thẳng đứng nên khoảng cách giữa hai phương tiện là:\\\\
$$|- %s| + |%s| = %s + %s = %s\\text{ (m)}.$$
\\end{enumEX}'''
                   % (sub_s, sub_s, plane_s, plane_s,
                      sub_s, plane_s, sub_s, plane_s, total_s))
                      
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

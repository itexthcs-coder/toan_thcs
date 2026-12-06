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


def bt_dang19_p4_b3_c1_ds7(self):
    # Dạng 19: Ứng dụng Hình học – Tỉ số thể tích hình lập phương và tính dung tích theo lít
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        a1_dec = random.choice([Decimal('1.2'), Decimal('1.4'), Decimal('1.6'), Decimal('1.8')])
        k_dec = random.choice([Decimal('1.5'), Decimal('2.5')])
        a2_dec = a1_dec * k_dec
        ty_so_v = k_dec ** 3
        v2_m3 = a2_dec ** 3
        v2_lit = (v2_m3 * Decimal('1000')).quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        
        str_a1 = str(a1_dec).replace('.', ',')
        str_k = str(k_dec).replace('.', ',')
        str_a2 = str(a2_dec).replace('.', ',')
        str_ty_so = str(ty_so_v).replace('.', ',')
        str_v2_m3 = str(v2_m3).replace('.', ',')
        
        noidungcauhoi = ("""Một kỹ sư thiết kế hai bể chứa nước dạng hình lập phương không nắp bằng inox (minh họa như hình vẽ). Bể thứ nhất có độ dài cạnh là $%s\\text{ m}$; bể thứ hai có độ dài cạnh gấp $%s$ lần độ dài cạnh của bể thứ nhất. Hỏi thể tích của bể thứ hai gấp bao nhiêu lần thể tích của bể thứ nhất? Tính cụ thể thể tích nước tối đa (tính theo lít, biết $1\\text{ m}^3 = 1\\,000\\text{ lít}$) mà bể thứ hai có thể chứa được.\\\\
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (1.6,0);
\\coordinate (C) at (2.1,0.5);
\\coordinate (D) at (0.5,0.5);
\\coordinate (A1) at (0,1.6);
\\coordinate (B1) at (1.6,1.6);
\\coordinate (C1) at (2.1,2.1);
\\coordinate (D1) at (0.5,2.1);
\\draw[line width=1pt] (A)--(B)--(C) (A)--(A1) (B)--(B1) (C)--(C1) (A1)--(B1)--(C1)--(D1)--cycle;
\\draw[line width=1pt, dashed] (A)--(D)--(C) (D)--(D1);
\\node[below] at (0.8,0) {$a$};
\\coordinate (E) at (3.6,0);
\\coordinate (F) at (6.0,0);
\\coordinate (G) at (6.75,0.75);
\\coordinate (H) at (4.35,0.75);
\\coordinate (E1) at (3.6,2.4);
\\coordinate (F1) at (6.0,2.4);
\\coordinate (G1) at (6.75,3.15);
\\coordinate (H1) at (4.35,3.15);
\\draw[line width=1pt] (E)--(F)--(G) (E)--(E1) (F)--(F1) (G)--(G1) (E1)--(F1)--(G1)--(H1)--cycle;
\\draw[line width=1pt, dashed] (E)--(H)--(G) (H)--(H1);
\\node[below] at (4.8,0) {$%s a$};
\\end{tikzpicture}
\\end{center}""" % (
            str_a1, str_k, str_k
        ))
        
        loigiai = ("""Gọi độ dài cạnh của bể thứ nhất là $a = %s\\text{ m}$ thì độ dài cạnh của bể thứ hai là $%s a$.\\\\
Thể tích của bể thứ nhất là: $V_1 = a^3$.\\\\
Thể tích của bể thứ hai là: $V_2 = (%s a)^3 = (%s)^3 \\cdot a^3 = %s a^3$.\\\\
Vậy thể tích của bể thứ hai gấp $(%s)^3 = %s$ lần thể tích của bể thứ nhất.\\\\
Độ dài cạnh của bể thứ hai là: $%s \\cdot %s = %s\\text{ (m)}$.\\\\
Thể tích của bể thứ hai là: $V_2 = (%s)^3 = %s\\text{ (m}^3\\text{)}$.\\\\
Đổi sang đơn vị lít: $%s \\cdot 1\\,000 = %s\\text{ (lít)}$.\\\\
Vậy bể thứ hai có thể chứa tối đa $%s$ lít nước.""" % (
            str_a1, str_k,
            str_k, str_k, str_ty_so,
            str_k, str_ty_so,
            str_a1, str_k, str_a2,
            str_a2, str_v2_m3,
            str_v2_m3, v2_lit,
            v2_lit
        ))
        
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

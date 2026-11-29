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

# Dạng 13: Tìm kích thước để diện tích xung quanh hình chóp tứ giác đều lớn nhất
def bt_dang13_p4_b2_c10_hh8(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Tổng a + d = 2*k => S_xq = 2*a*d = 2*a*(2k - a) = 2*(k^2 - (a - k)^2) <= 2*k^2
        # Dấu "=" xảy ra khi a = d = k (thỏa mãn d > a/2 vì k > k/2)
        k = random.choice([8, 10, 12, 14, 16, 18, 20])
        tong = 2 * k
        S_max = 2 * (k**2)
        
        noidungcauhoi = ('''Một hình chóp tứ giác đều có tổng độ dài của một cạnh đáy và một trung đoạn bằng $%s\\text{ cm}$. Hãy tìm độ dài cạnh đáy và trung đoạn để diện tích xung quanh của hình chóp đạt giá trị lớn nhất, và tính giá trị lớn nhất đó.'''
                         % (tong))
        
        loigiai = ('''Gọi độ dài cạnh đáy của hình chóp tứ giác đều là $a\\text{ (cm)}$ và độ dài trung đoạn là $d\\text{ (cm)}$ ($a > 0, d > 0$).\\
- Theo đề bài, ta có $a + d = %s \\Rightarrow d = %s - a$.\\
- Nửa chu vi mặt đáy của hình chóp là $p = \\dfrac{4a}{2} = 2a\\text{ (cm)}$.\\
- Diện tích xung quanh của hình chóp tứ giác đều là:\\
$S_{xq} = p \\cdot d = 2a(%s - a) = -2a^2 + %s a = -2(a^2 - %s a + %s) + %s = -2(a - %s)^2 + %s$.\\
- Vì $(a - %s)^2 \\ge 0$ với mọi $a$ nên $-2(a - %s)^2 + %s \\le %s$.\\
- Dấu "=" xảy ra khi và chỉ khi $a - %s = 0 \\Leftrightarrow a = %s\\text{ (cm)}$. Khi đó $d = %s - %s = %s\\text{ (cm)}$ (thỏa mãn điều kiện tồn tại hình chóp vì $d = %s > \\dfrac{a}{2} = %s$).\\
Vậy diện tích xung quanh của hình chóp đạt giá trị lớn nhất bằng $%s\\text{ cm}^2$ khi độ dài cạnh đáy bằng $%s\\text{ cm}$ và độ dài trung đoạn bằng $%s\\text{ cm}$.'''
                   % (tong, tong, tong, 2*tong, tong, k**2, S_max, k, S_max, k, k, S_max, S_max, k, k, tong, k, k, k, k//2, S_max, k, k))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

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
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import time
from functools import wraps
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def fmt_vn(val):
    return str(val).replace('.', ',')

def fmt_int_vn(n):
    return f"{int(n):,}".replace(',', '.')

def bt_dang8_p4_b1_c2_ds7(self):
    # Dạng 8: Tìm số tự nhiên để phân số viết được dưới dạng số thập phân vô hạn tuần hoàn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        b = randint(1, 6)
        max_x = randint(15, 22)
        
        loai_x = [x_val for x_val in range(0, max_x) if (x_val + b) % 7 == 0]
        loai_str = '; '.join(str(v) for v in loai_x)
        
        noidungcauhoi = ("""Cho phân số $Q = \\dfrac{x + %s}{14}$ với $x \\in \\mathbb{N}$ và $x < %s$. Tìm các giá trị của $x$ để $Q$ viết được dưới dạng số thập phân vô hạn tuần hoàn.""" % (b, max_x))
        
        loigiai = ("""Ta có mẫu số $14 = 2 \\cdot 7$ chứa ước nguyên tố $7$ khác $2$ và $5$.\\\\*
Để phân số $Q = \\dfrac{x + %s}{14}$ viết được dưới dạng số thập phân vô hạn tuần hoàn thì sau khi rút gọn về phân số tối giản, mẫu số của $Q$ vẫn phải chứa ước nguyên tố $7$.\\\\*
Do đó, tử số $x + %s$ không chia hết cho $7$.\\\\*
Xét các giá trị $x \\in \\mathbb{N}$, $x < %s$ mà $x + %s$ chia hết cho $7$:\\\\*
Ta thấy $(x + %s) \\vdots 7 \\Rightarrow x \\in \\{%s\\}$.\\\\*
Loại đi các giá trị trên, các giá trị của $x$ cần tìm là: $x \\in \\{0; 1; 2; \\dots; %s\\} \\setminus \\{%s\\}$.""" % (
            b, b, max_x, b, b, loai_str, max_x - 1, loai_str
        ))
        
    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n\\end{minipage}\n\n')
    return content

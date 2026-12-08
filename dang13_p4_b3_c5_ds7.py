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

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = str(val)
    elif isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
    else:
        s = str(val)
    return s.replace('.', ',')
def bt_dang13_p4_b3_c5_ds7(self):
    # Dạng 13: Tính tốc độ biến thiên trung bình trên toàn giai đoạn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        yr1 = choice([2014, 2015, 2016])
        so_nam = choice([6, 8, 10])
        yr2 = yr1 + so_nam
        rate_10 = randint(22, 36)
        rate = Decimal(rate_10) / Decimal(10)
        y1_10 = randint(250, 350)
        y1 = Decimal(y1_10) / Decimal(10)
        y2 = y1 + rate * Decimal(so_nam)
        diff = y2 - y1
        
        noidungcauhoi = (
            '''Một biểu đồ đoạn thẳng theo dõi chỉ số năng suất của một dây chuyền sản xuất từ năm $%s$ đến năm $%s$ có điểm đầu ứng với năm $%s$ đạt giá trị $y_1 = %s$ và điểm cuối ứng với năm $%s$ đạt giá trị $y_2 = %s$ (các năm trung gian có sự trồi sụt thất thường). Hãy tính mức tăng trung bình mỗi năm trên toàn giai đoạn từ năm $%s$ đến năm $%s$ và giải thích ý nghĩa thực tế của con số này.'''
            % (yr1, yr2, yr1, fmt_vn(y1), yr2, fmt_vn(y2), yr1, yr2)
        )
        
        loigiai = (
            '''Tổng thời gian của giai đoạn khảo sát là:\\\\*
$%s - %s = %s$ (năm).\\\\*
Tổng mức tăng của chỉ số năng suất sau $%s$ năm là:\\\\*
$%s - %s = %s$ (đơn vị).\\\\*
Mức tăng trung bình mỗi năm trên toàn giai đoạn là:\\\\*
$\\dfrac{%s}{%s} = %s$ (đơn vị/năm).\\\\*
\\textbf{Ý nghĩa:} Con số $%s$ cho biết nếu bỏ qua sự trồi sụt ở các năm trung gian và coi như chỉ số năng suất tăng đều đặn qua từng năm, thì mỗi năm chỉ số này tăng thêm $%s$ đơn vị để đi từ mức $%s$ (năm $%s$) lên mức $%s$ (năm $%s$).'''
            % (
                yr2, yr1, so_nam,
                so_nam, fmt_vn(y2), fmt_vn(y1), fmt_vn(diff),
                fmt_vn(diff), so_nam, fmt_vn(rate),
                fmt_vn(rate), fmt_vn(rate), fmt_vn(y1), yr1, fmt_vn(y2), yr2
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content

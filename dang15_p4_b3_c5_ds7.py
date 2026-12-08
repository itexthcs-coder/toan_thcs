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
def bt_dang15_p4_b3_c5_ds7(self):
    # Dạng 15: Lập biểu đồ đoạn thẳng từ dữ liệu tần số tích lũy
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d1 = randint(10, 16)
        d2 = randint(12, 18)
        d3 = randint(8, 14)
        d4 = randint(15, 22)
        d5 = randint(16, 24)
        c1 = d1
        c2 = c1 + d2
        c3 = c2 + d3
        c4 = c3 + d4
        c5 = c4 + d5
        
        bang_goc = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Ngày & Ngày $1$ & Ngày $2$ & Ngày $3$ & Ngày $4$ & Ngày $5$ \\\\ \\hline\n'
            'Số sản phẩm mới & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (d1, d2, d3, d4, d5)
        
        bang_tl = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Ngày & Ngày $1$ & Ngày $2$ & Ngày $3$ & Ngày $4$ & Ngày $5$ \\\\ \\hline\n'
            'Tổng sản phẩm tích lũy & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (c1, c2, c3, c4, c5)
        
        noidungcauhoi = (
            '''Số sản phẩm mới hoàn thành trong từng ngày của một tổ sản xuất trong $5$ ngày đầu tuần được cho trong bảng sau:%s
Hãy lập bảng thống kê \\textbf{tổng số sản phẩm tích lũy} tính đến cuối mỗi ngày và giải thích tại sao biểu đồ đoạn thẳng biểu diễn số liệu tích lũy này không bao giờ có đoạn thẳng đi xuống.'''
            % bang_goc
        )
        
        loigiai = (
            '''Tổng số sản phẩm tích lũy tính đến cuối mỗi ngày được tính bằng cách cộng dồn số sản phẩm hoàn thành từ ngày đầu tiên đến ngày đang xét:\\\\*
- Cuối ngày $1$: $%s$ (sản phẩm);\\\\*
- Cuối ngày $2$: $%s + %s = %s$ (sản phẩm);\\\\*
- Cuối ngày $3$: $%s + %s = %s$ (sản phẩm);\\\\*
- Cuối ngày $4$: $%s + %s = %s$ (sản phẩm);\\\\*
- Cuối ngày $5$: $%s + %s = %s$ (sản phẩm).\\\\*
Ta có bảng thống kê tổng số sản phẩm tích lũy:%s
\\textbf{Giải thích:} Vì số sản phẩm hoàn thành thêm trong mỗi ngày luôn là một số không âm (lớn hơn hoặc bằng $0$), nên tổng số sản phẩm tích lũy của ngày sau luôn lớn hơn hoặc bằng ngày trước. Do đó trên biểu đồ đoạn thẳng biểu diễn dữ liệu tích lũy, các đoạn thẳng chỉ có thể đi lên hoặc đi ngang (nếu ngày đó không làm thêm sản phẩm nào), không bao giờ đi xuống.'''
            % (
                c1,
                c1, d2, c2,
                c2, d3, c3,
                c3, d4, c4,
                c4, d5, c5,
                bang_tl
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content

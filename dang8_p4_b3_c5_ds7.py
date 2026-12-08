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
def bt_dang8_p4_b3_c5_ds7(self):
    # Dạng 8: Tính tổng chênh lệch tuyệt đối (Biên độ dao động toàn phần) của đường gấp khúc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        t1 = randint(16, 20)
        t2 = t1 + randint(4, 7)
        t3 = t2 + randint(5, 8)
        t4 = t3 - randint(3, 6)
        t5 = t4 - randint(4, 6)
        t6 = t5 + randint(2, 5)
        temps = [t1, t2, t3, t4, t5, t6]
        t_max = max(temps)
        t_min = min(temps)
        bien_do = t_max - t_min
        
        c1 = abs(t2 - t1)
        c2 = abs(t3 - t2)
        c3 = abs(t4 - t3)
        c4 = abs(t5 - t4)
        c5 = abs(t6 - t5)
        tong_chang = c1 + c2 + c3 + c4 + c5
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Thời điểm & $6\\text{h}$ & $9\\text{h}$ & $12\\text{h}$ & $15\\text{h}$ & $18\\text{h}$ & $21\\text{h}$ \\\\ \\hline\n'
            'Nhiệt độ ($^\\circ\\text{C}$) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % tuple(temps)
        
        noidungcauhoi = (
            '''Một biểu đồ đoạn thẳng biểu diễn nhiệt độ $T$ ($^\\circ\\text{C}$) tại $6$ thời điểm liên tiếp trong ngày như bảng sau:%s
Hãy tính:\\\\*
a) Biên độ nhiệt độ trong ngày (hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất).\\\\*
b) Tổng các độ thay đổi tuyệt đối qua từng chặng liên tiếp và giải thích tại sao kết quả này lớn hơn biên độ nhiệt độ.'''
            % bang
        )
        
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Nhiệt độ cao nhất trong ngày là $%s^\\circ\\text{C}$ và nhiệt độ thấp nhất là $%s^\\circ\\text{C}$.\\\\*
Biên độ nhiệt độ trong ngày là: $%s - %s = %s^\\circ\\text{C}$.
\\item Độ thay đổi tuyệt đối của nhiệt độ qua từng chặng liên tiếp là:\\\\*
- Từ $6\\text{h}$ đến $9\\text{h}$: $|%s - %s| = %s^\\circ\\text{C}$;\\\\*
- Từ $9\\text{h}$ đến $12\\text{h}$: $|%s - %s| = %s^\\circ\\text{C}$;\\\\*
- Từ $12\\text{h}$ đến $15\\text{h}$: $|%s - %s| = %s^\\circ\\text{C}$;\\\\*
- Từ $15\\text{h}$ đến $18\\text{h}$: $|%s - %s| = %s^\\circ\\text{C}$;\\\\*
- Từ $18\\text{h}$ đến $21\\text{h}$: $|%s - %s| = %s^\\circ\\text{C}$.\\\\*
Tổng các độ thay đổi tuyệt đối qua từng chặng là: $%s + %s + %s + %s + %s = %s^\\circ\\text{C}$.\\\\*
Kết quả này lớn hơn biên độ nhiệt độ ($%s^\\circ\\text{C} > %s^\\circ\\text{C}$) vì trong ngày nhiệt độ không biến thiên đơn điệu một chiều mà có sự đổi chiều tăng rồi giảm, sau đó lại tăng trở lại.
\\end{enumEX}'''
            % (
                t_max, t_min, t_max, t_min, bien_do,
                t2, t1, c1,
                t3, t2, c2,
                t4, t3, c3,
                t5, t4, c4,
                t6, t5, c5,
                c1, c2, c3, c4, c5, tong_chang,
                tong_chang, bien_do
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content

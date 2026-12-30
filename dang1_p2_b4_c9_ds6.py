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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang1_p2_b4_c9_ds6(self):
    noidungcauhoi = 'Xét tính đúng sai của các khẳng định sau về cách vẽ và đọc biểu đồ cột kép:'
    p1 = (
        ('\\True Trên biểu đồ cột kép chuẩn, hai cột trong cùng một nhóm và giữa các nhóm phải có chiều rộng bằng nhau',
         'Đúng. Mọi hình chữ nhật trên biểu đồ cột kép đều có bề rộng bằng nhau; độ cao mới biểu thị giá trị số liệu.'),
        ('Trên biểu đồ cột kép, dãy số liệu nào có tổng lớn hơn thì phải vẽ các cột có bề rộng lớn hơn',
         'Sai. Chiều rộng các cột luôn phải bằng nhau để đảm bảo so sánh trực quan chính xác.'),
    )
    p2 = (
        ('\\True Khi ghép hai biểu đồ cột có cùng các nhóm trên trục ngang và cùng đơn vị đo, ta thu được biểu đồ cột kép',
         'Đúng. Biểu đồ cột kép ghép hai biểu đồ cột cùng trục ngang thành một để thuận tiện so sánh từng cặp số liệu.'),
        ('Hai biểu đồ cột có tên các nhóm trên trục ngang hoàn toàn khác nhau vẫn ghép thành một biểu đồ cột kép hợp lệ',
         'Sai. Muốn ghép thành biểu đồ cột kép phải chung các hạng mục trên trục ngang và tương thích về đơn vị.'),
    )
    p3 = (
        ('\\True Trong một số biểu đồ cột kép có các giá trị lớn và sát nhau, đoạn từ gốc $0$ đến vạch chia đầu tiên có thể được thu gọn',
         'Đúng. Việc thu gọn khoảng từ gốc $0$ đến mốc đầu tiên giúp làm rõ phần chênh lệch giữa hai dãy số lớn.'),
        ('Biểu đồ thanh ngang kép không thể biểu diễn được bảng thống kê hai dãy vốn đang vẽ bằng biểu đồ cột kép đứng',
         'Sai. Bảng thống kê hai dãy hoàn toàn có thể biểu diễn bằng cả biểu đồ cột kép đứng lẫn biểu đồ thanh ngang kép.'),
    )
    p4 = (
        ('\\True Để tránh nhầm lẫn, hai dãy cột trong biểu đồ cột kép cần được phân biệt bằng màu sắc hoặc kí hiệu gạch khác nhau kèm chú thích',
         'Đúng. Phân biệt màu/gạch chéo và ghi chú thích giúp người đọc xác định đúng từng dãy số liệu.'),
        ('Khi các số liệu của cả hai dãy đều có phần thập phân thì không thể vẽ biểu đồ cột kép',
         'Sai. Biểu đồ cột kép vẫn vẽ bình thường cho số liệu thập phân (ví dụ $15,6$ hoặc $162,1$).'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])

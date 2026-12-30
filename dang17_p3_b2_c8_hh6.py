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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang17_p3_b2_c8_hh6(self):
    b = random.choice([3, 4, 5, 6, 7])
    d = random.choice([2, 3, 4, 5, 6])
    a = b + d
    p_val = a * b
    ans = a + b + 1
    kq_str = str(ans)
    noidungcauhoi = (
        'Trong giờ thực hành đo đạc ngoài trời, một nhóm học sinh cắm các cọc tiêu thẳng hàng dọc theo một mép đường thẳng $xy$. '
        'Bạn An đứng ngay tại vị trí cọc tiêu $C$ (không phải hai cọc đầu mút), nhận thấy số cọc tiêu nằm trên tia $Cx$ (khác $C$) nhiều hơn số cọc tiêu nằm trên tia $Cy$ (khác $C$) là $%d$ cọc. '
        'Ngoài ra, nếu chọn một cọc bất kì phía $Cx$ và một cọc bất kì phía $Cy$ để tạo thành một cặp hai cọc nằm khác phía đối với cọc $C$, thì có tất cả $%d$ cách chọn như vậy. '
        'Hỏi nhóm học sinh đã cắm tất cả bao nhiêu cọc tiêu trên mép đường thẳng $xy$ (tính cả cọc $C$)?'
    ) % (d, p_val)
    loigiai = (
        'Gọi $a$ là số cọc tiêu trên tia $Cx$ (khác $C$) và $b$ là số cọc tiêu trên tia $Cy$ (khác $C$).\\\\\n'
        'Theo đề bài, $a - b = %d$ và số cặp hai cọc nằm khác phía đối với cọc $C$ là $a \\cdot b = %d$.\\\\\n'
        'Suy ra $a = %d$ và $b = %d$ (vì $%d - %d = %d$ và $%d \\cdot %d = %d$).\\\\\n'
        'Vậy tổng số cọc tiêu đã cắm trên mép đường thẳng $xy$ (kể cả cọc $C$) là: $%d + %d + 1 = %d$ (cọc tiêu).'
    ) % (d, p_val, a, b, a, b, d, a, b, p_val, a, b, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

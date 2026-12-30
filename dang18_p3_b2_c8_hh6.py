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
def bt_dang18_p3_b2_c8_hh6(self):
    a = random.choice([4, 5, 6, 7, 8, 9])
    b = random.choice([4, 5, 6, 7, 8, 9])
    ans = 2 * a * b
    kq_str = str(ans)
    noidungcauhoi = (
        'Một tuyến đường sắt đô thị chạy thẳng qua ga trung tâm $O$ theo hai hướng ngược nhau: nhánh phía Bắc (theo tia $Ox$) có $%d$ nhà ga (không tính ga $O$), và nhánh phía Nam (theo tia $Oy$) có $%d$ nhà ga (không tính ga $O$). '
        'Hỏi có tất cả bao nhiêu lộ trình một chiều phân biệt (xác định rõ ga xuất phát và ga kết thúc khác ga $O$) sao cho tàu phải chạy qua ga trung tâm $O$ (tức ga $O$ nằm giữa ga xuất phát và ga kết thúc)?'
    ) % (a, b)
    loigiai = (
        'Để ga $O$ nằm giữa ga xuất phát và ga kết thúc, hai ga này phải nằm trên hai tia đối nhau $Ox$ và $Oy$ (tức một ga ở nhánh phía Bắc, một ga ở nhánh phía Nam):\\\\\n'
        '- Chiều từ nhánh phía Bắc sang nhánh phía Nam: có $%d$ cách chọn ga xuất phát và $%d$ cách chọn ga kết thúc, nên có $%d \\cdot %d = %d$ (lộ trình).\\\\\n'
        '- Chiều từ nhánh phía Nam sang nhánh phía Bắc: tương tự có $%d \\cdot %d = %d$ (lộ trình).\\\\\n'
        'Vậy tổng số lộ trình thỏa mãn là: $%d + %d = %d$ (lộ trình).'
    ) % (a, b, a, b, a * b, b, a, a * b, a * b, a * b, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

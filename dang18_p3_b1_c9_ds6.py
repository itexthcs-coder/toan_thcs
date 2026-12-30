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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang18_p3_b1_c9_ds6(self):
    c_xm = random.randint(12, 19)
    c_oto = random.randint(3, 7)
    c_xd = random.randint(4, 8)
    c_db = random.randint(2, 5)
    tot = c_xm + c_oto + c_xd + c_db
    ask = random.choice(['xm_diff', 'tot'])
    noidungcauhoi = (
        'Kết quả lập phiếu hỏi thu thập phương tiện đến trường của các thầy, cô giáo trong một trường THCS được ghi bằng vạch kiểm đếm (mỗi gạch $/$ ứng với $1$ người) như bảng sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|}\n'
        '\\hline\n'
        'Xe máy & %s \\\\\n'
        '\\hline\n'
        'Ô tô & %s \\\\\n'
        '\\hline\n'
        'Xe đạp & %s \\\\\n'
        '\\hline\n'
        'Đi bộ & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
    ) % ('/' * c_xm, '/' * c_oto, '/' * c_xd, '/' * c_db)
    if ask == 'tot':
        ans = tot
        noidungcauhoi += 'Có tất cả bao nhiêu thầy, cô giáo đã tham gia trả lời phiếu hỏi trên?'
        end_txt = 'Tổng số thầy, cô giáo tham gia là: $%d + %d + %d + %d = %d$.' % (c_xm, c_oto, c_xd, c_db, tot)
    else:
        ans = c_xm - (c_oto + c_xd + c_db)
        if ans < 0:
            ans = (c_oto + c_xd + c_db) - c_xm
            noidungcauhoi += 'Tổng số thầy, cô giáo đi ô tô, xe đạp và đi bộ nhiều hơn số thầy, cô đi xe máy là bao nhiêu người?'
            end_txt = 'Tổng số người đi ô tô, xe đạp và đi bộ là $%d + %d + %d = %d$; nhiều hơn số đi xe máy ($%d$) là $%d - %d = %d$.' % (c_oto, c_xd, c_db, c_oto + c_xd + c_db, c_xm, c_oto + c_xd + c_db, c_xm, ans)
        else:
            noidungcauhoi += 'Số thầy, cô giáo đi xe máy nhiều hơn tổng số thầy, cô giáo đi ba phương tiện còn lại (ô tô, xe đạp, đi bộ) là bao nhiêu người?'
            end_txt = 'Tổng số người đi ba phương tiện còn lại là $%d + %d + %d = %d$; ít hơn số đi xe máy ($%d$) là $%d - %d = %d$.' % (c_oto, c_xd, c_db, c_oto + c_xd + c_db, c_xm, c_xm, c_oto + c_xd + c_db, ans)
    kq_str = str(ans)
    loigiai = ('Đếm vạch kiểm ở bốn dòng được: Xe máy $%d$, Ô tô $%d$, Xe đạp $%d$, Đi bộ $%d$.\\\\\n%s Vậy đáp án là $%d$.' % (c_xm, c_oto, c_xd, c_db, end_txt, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

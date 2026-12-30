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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang14_p4_b1_c9_ds6(self):
    n_tot = random.choice([80, 100, 120])
    obs_bad = random.choice([18, 24, 30])
    ask_bad = random.choice([5, 8, 10])
    diff = obs_bad - ask_bad
    noidungcauhoi = (
        'Để thống kê tỉ lệ vi phạm quy định làm bài (ví dụ quên ghi tên hoặc không tự làm bài) trong một nhóm gồm $%d$ lượt nộp bài, người ta thử hai cách thu thập dữ liệu:\\\\\n'
        '- Cách $1$: Hỏi trực tiếp từng người xem họ có vi phạm không, thu được $%d$ lượt thừa nhận vi phạm.\\\\\n'
        '- Cách $2$: Kiểm tra trực tiếp bằng hệ thống đối chiếu dữ liệu, phát hiện thực tế có $%d$ lượt vi phạm.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao kết quả ở hai cách thu thập lại chênh lệch nhau và cách nào đáng tin cậy hơn.\n'
        '\\item Tính tỉ lệ phần trăm số lượt vi phạm thực tế và số lượt không thừa nhận vi phạm khi hỏi trực tiếp.\n'
        '\\end{enumEX}'
    ) % (n_tot, ask_bad, obs_bad)
    pct_real = _fmt_dec((Decimal(obs_bad * 100) / Decimal(n_tot)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi hỏi trực tiếp (Cách $1$), người vi phạm thường có tâm lí e ngại nên có thể trả lời không trung thực dẫn đến số liệu bị thiếu hụt.\\\\\n'
        'Cách $2$ (kiểm tra/quan sát trực tiếp trên dữ liệu) phản ánh đúng bản chất sự việc nên khách quan và đáng tin cậy hơn.\n'
        '\\item Tỉ lệ vi phạm thực tế là: $\\dfrac{%d}{%d} \\cdot 100\\%% = %s\\%%$.\\\\\n'
        'Số lượt vi phạm nhưng không thừa nhận khi hỏi trực tiếp là: $%d - %d = %d$ (lượt).\n'
        '\\end{enumEX}'
    ) % (obs_bad, n_tot, pct_real, obs_bad, ask_bad, diff)
    return _p4_wrap(noidungcauhoi, loigiai)

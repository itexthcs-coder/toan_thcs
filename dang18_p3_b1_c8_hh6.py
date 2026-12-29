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

def bt_dang18_p3_b1_c8_hh6(self):
    m = random.choice([4, 5, 6, 7])
    n = random.choice([4, 5, 6, 7])
    p = random.choice([2, 3])
    grid_pts = m * n
    new_pts = m + n - 2 * p
    ans = grid_pts + new_pts
    kq_str = str(ans)
    noidungcauhoi = ('Một khu dân cư được quy hoạch gồm $%d$ tuyến đường thẳng song song theo hướng Bắc – Nam và $%d$ tuyến đường thẳng song song theo hướng Đông – Tây (mỗi tuyến Bắc – Nam cắt mỗi tuyến Đông – Tây tại một ngã tư). Sau đó người ta mở thêm một đại lộ thẳng đi qua đúng $%d$ ngã tư có sẵn của lưới đường trên và cắt tất cả các tuyến đường còn lại tại các ngã tư hoàn toàn mới. Hỏi sau khi mở đại lộ, khu dân cư có tất cả bao nhiêu ngã tư?' % (m, n, p))
    loigiai = (
        'Số ngã tư ban đầu do $%d$ tuyến Bắc – Nam và $%d$ tuyến Đông – Tây tạo thành là: $%d \\cdot %d = %d$ (ngã tư).\\\\\n'
        'Mỗi ngã tư có sẵn mà đại lộ đi qua đã nằm trên đồng thời $1$ tuyến Bắc – Nam và $1$ tuyến Đông – Tây, nên $%d$ ngã tư có sẵn đó đã chiếm $%d$ tuyến Bắc – Nam và $%d$ tuyến Đông – Tây.\\\\\n'
        'Số tuyến đường còn lại mà đại lộ cắt tạo thành ngã tư mới là: $(%d - %d) + (%d - %d) = %d$ (ngã tư mới).\\\\\n'
        'Vậy tổng số ngã tư trên toàn khu dân cư là: $%d + %d = %d$ (ngã tư).'
    ) % (m, n, m, n, grid_pts, p, p, p, m, p, n, p, new_pts, grid_pts, new_pts, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

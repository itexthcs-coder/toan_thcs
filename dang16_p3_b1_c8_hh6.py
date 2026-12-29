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

def bt_dang16_p3_b1_c8_hh6(self):
    n1 = random.choice([4, 5, 6, 7])
    n2 = random.choice([3, 4, 5, 6])
    c_n1 = int(sp.binomial(n1, 2))
    cross = n1 * n2
    ans = c_n1 + 1 + cross
    kq_str = str(ans)
    noidungcauhoi = ('Một vùng du lịch biển có $%d$ điểm tham quan trên đất liền (không có ba điểm nào thẳng hàng) và $%d$ hòn đảo nằm dọc theo một đường thẳng. Biết rằng không có đường thẳng nào đi qua hai điểm đất liền lại đi qua một hòn đảo, và ngoài $%d$ hòn đảo trên thì không có ba địa điểm nào khác thẳng hàng. Người ta muốn vạch tất cả các tuyến đường thẳng trên bản đồ đi qua từng cặp hai địa điểm trong tổng số $%d$ địa điểm đó. Hỏi trên bản đồ có bao nhiêu đường thẳng phân biệt được vạch ra?' % (n1, n2, n2, n1 + n2))
    loigiai = (
        'Số đường thẳng phân biệt được vạch ra gồm:\\\\\n'
        '- Tuyến thẳng đi qua cả $%d$ hòn đảo: $1$ đường thẳng.\\\\\n'
        '- Các tuyến thẳng nối từng cặp địa điểm trên đất liền: $\\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng).\\\\\n'
        '- Các tuyến thẳng nối $1$ điểm đất liền với $1$ hòn đảo: $%d \\cdot %d = %d$ (đường thẳng).\\\\\n'
        'Vậy tổng số đường thẳng phân biệt là: $1 + %d + %d = %d$ (đường thẳng).'
    ) % (n2, n1, n1 - 1, c_n1, n1, n2, cross, c_n1, cross, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

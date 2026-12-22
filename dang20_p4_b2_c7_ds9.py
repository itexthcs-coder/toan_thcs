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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def bt_dang20_p4_b2_c7_ds9(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        valid_cases = []
        for target_pct in [85, 88, 90, 92, 95]:
            fail_target = 100 - target_pct
            for n1 in [100, 120, 150, 160, 200, 250]:
                for p1 in range(72, target_pct):
                    if (n1 * (100 - p1)) % 100 == 0:
                        n_fail = n1 * (100 - p1) // 100
                        if (n_fail * 100) % fail_target == 0:
                            total_new = (n_fail * 100) // fail_target
                            if total_new > n1:
                                valid_cases.append((n1, n_fail, p1, target_pct, fail_target, total_new))

        n1, n_fail, p1, target_pct, fail_target, total_new = random.choice(valid_cases)
        n_pass1 = n1 - n_fail
        need = total_new - n1

        noidungcauhoi = (
            'Một nông trại kiểm tra chất lượng $%s$ quả bưởi thu hoạch đợt đầu thì phát hiện có $%s$ quả không đạt tiêu chuẩn xuất khẩu.\\\\ '
            'a) Tính tần số tương đối của số quả bưởi đạt tiêu chuẩn xuất khẩu trong đợt đầu.\\\\ '
            'b) Ở đợt thu hoạch thứ hai, nông trại muốn nâng tỉ lệ quả bưởi đạt tiêu chuẩn xuất khẩu tính chung cho cả hai đợt lên mức $%s\\%%$. Hỏi trong đợt thứ hai, nông trại cần thu hoạch thêm ít nhất bao nhiêu quả bưởi đạt tiêu chuẩn (giả sử đợt hai không có quả nào hỏng)?' % (
                n1, n_fail, target_pct
            )
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Số quả bưởi đạt tiêu chuẩn xuất khẩu trong đợt đầu là $%s - %s = %s$ (quả).\\\\ '
            'Tần số tương đối tương ứng là: $f = \\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$.\n'
            '\\item Khi tỉ lệ đạt chuẩn chung cả hai đợt đạt $%s\\%%$ thì $%s$ quả không đạt chuẩn chiếm $100\\%% - %s\\%% = %s\\%%$ tổng số quả cả hai đợt.\\\\ '
            'Tổng số quả bưởi cả hai đợt cần đạt là: $%s : %s\\%% = %s$ (quả).\\\\ '
            'Vậy ở đợt thứ hai, nông trại cần thu hoạch thêm ít nhất: $%s - %s = %s$ (quả bưởi đạt tiêu chuẩn).\n'
            '\\end{enumEX}' % (
                n1, n_fail, n_pass1,
                n_pass1, n1, p1,
                target_pct, n_fail, target_pct, fail_target,
                n_fail, fail_target, total_new,
                total_new, n1, need
            )
        )
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

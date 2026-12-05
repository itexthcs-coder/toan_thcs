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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang20_p2_b3_c2_ds7(self):
    # Dạng 20: Ứng dụng thực tế - Theo dõi nhiệt độ khí tượng
    t_base = random.choice([11, 12, 13, 14])
    d_dec = random.choice([3, 4, 6])
    tA = Decimal("-%s.%s" % (t_base, d_dec))
    tB_str = "-%s,(%s)" % (t_base, d_dec)
    tC = Decimal("-%s.75" % (t_base - 4))
    tD = Decimal("-%s.1" % (t_base + 3))
    diff_val = abs(tD) - abs(tC)

    def fmt(val):
        return str(val).replace(".", ",")

    noidungcauhoi = ("""Bảng ghi nhận nhiệt độ trung bình vào lúc $2$ giờ sáng tại bốn trạm quan trắc khí tượng quốc tế trong một ngày mùa đông như sau:
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|}
\\hline
\\textbf{Trạm quan trắc} & Trạm A & Trạm B & Trạm C & Trạm D \\\\
\\hline
\\textbf{Nhiệt độ ($^\\circ\\text{C}$)} & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Xét tính đúng sai của các khẳng định sau:""" % (fmt(tA), tB_str, fmt(tC), fmt(tD)))

    nb_da_1_s = "\\True Nhiệt độ tại Trạm A thấp hơn nhiệt độ tại Trạm B"
    nb_da_1_d = "Nhiệt độ tại Trạm A cao hơn nhiệt độ tại Trạm B"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ("""Ta có $|%s| = %s < %s,%s%s... = |%s|$. Vì hai số đều âm nên $%s > %s$, tức là nhiệt độ tại Trạm A cao hơn tại Trạm B.""" % (fmt(tA), fmt(abs(tA)), abs(int(tA)), d_dec, d_dec, tB_str, fmt(tA), tB_str))

    th_da_1_d = "\\True Trạm D là nơi có thời tiết lạnh nhất trong bốn trạm quan trắc"
    th_da_1_s = "Trạm C là nơi có thời tiết lạnh nhất trong bốn trạm quan trắc"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ("""So sánh các nhiệt độ âm: $%s < %s < %s < %s$. Trạm D có nhiệt độ thấp nhất nên lạnh nhất.""" % (fmt(tD), tB_str, fmt(tA), fmt(tC)))

    vd_da_1_d = "\\True Độ chênh lệch nhiệt độ giữa Trạm C và Trạm D là $%s^\\circ\\text{C}$" % (fmt(diff_val))
    vd_da_1_s = "Độ chênh lệch nhiệt độ giữa Trạm C và Trạm D là $%s^\\circ\\text{C}$" % (fmt(diff_val + Decimal("1.0")))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ("""Độ chênh lệch nhiệt độ giữa Trạm C và Trạm D là: $|(%s) - (%s)| = %s^\\circ\\text{C}$.""" % (fmt(tC), fmt(tD), fmt(diff_val)))

    vdc_da_1_d = "\\True Giá trị tuyệt đối của nhiệt độ tại Trạm B lớn hơn giá trị tuyệt đối của nhiệt độ tại Trạm A"
    vdc_da_1_s = "Giá trị tuyệt đối của nhiệt độ tại Trạm B bằng giá trị tuyệt đối của nhiệt độ tại Trạm A"
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ("""Ta có $|%s| = %s,(%s) = %s,%s%s%s...$ và $|%s| = %s = %s,%s00...$. Vì $%s,%s%s%s... > %s,%s00...$ nên giá trị tuyệt đối của nhiệt độ tại Trạm B lớn hơn tại Trạm A.""" % (tB_str, abs(int(tA)), d_dec, abs(int(tA)), d_dec, d_dec, d_dec, fmt(tA), fmt(abs(tA)), abs(int(tA)), d_dec, abs(int(tA)), d_dec, d_dec, d_dec, abs(int(tA)), d_dec))

    def count_true_answers(answers):
        return sum("\\True" in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
    random.shuffle(combined_nb)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)

    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    random.shuffle(combined_th)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)

    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    random.shuffle(combined_vd)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)

    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
    random.shuffle(combined_vdc)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ("\\begin{minipage}{\\textwidth} \n"
               "\\begin{ex}\n" + str(noidungcauhoi) + "\n"
               "\\choiceTFn \n"
               "{" + str(shuffled_answers_nb[0]) + "}\n"
               "{" + str(shuffled_answers_th[0]) + "}\n"
               "{" + str(shuffled_answers_vd[0]) + "}\n"
               "{" + str(shuffled_answers_vdc[0]) + "}\n"
               "\\loigiai{ \n"
               "\\begin{enumEX}[a)]{1} \n"
               "\\item " + str(shuffled_solutions_nb[0]) + "\n"
               "\\item " + str(shuffled_solutions_th[0]) + "\n"
               "\\item " + str(shuffled_solutions_vd[0]) + "\n"
               "\\item " + str(shuffled_solutions_vdc[0]) + "\n"
               "\\end{enumEX}} \n"
               "\\end{ex}\n \\end{minipage}\n\n")
    return content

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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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


def bt_dang15_p2_b1_c5_ds7(self):
    # Dạng 15: Phản biện mệnh đề sai lầm về dữ liệu có sắp thứ tự
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        examples = [
            ("bậc quân hàm (Thiếu úy, Trung úy, Thượng úy, Đại úy)", "bậc quân hàm tăng dần từ Thiếu úy đến Đại úy"),
            ("cấp độ cảnh báo thiên tai (Cấp độ thấp, Cấp độ trung bình, Cấp độ cao, Cấp độ khẩn cấp)", "mức độ nguy hiểm tăng dần từ thấp đến khẩn cấp"),
            ("hạng huy chương thể thao (Huy chương Đồng, Huy chương Bạc, Huy chương Vàng)", "thành tích tăng dần từ Đồng, Bạc đến Vàng")
        ]
        ex_text, ex_reason = random.choice(examples)

        noidungcauhoi = (
            'Một học sinh phát biểu nhận định sau: \\textit{"Mọi dãy dữ liệu có thể sắp xếp theo thứ tự tăng dần hoặc giảm dần đều là dãy số liệu"}.\\\\'
            "\\begin{center}"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]"
            "\\draw[line width=1pt] (0,0) rectangle (4.2,1.2);"
            "\\node at (2.1,0.6) {Dữ liệu có thứ tự};"
            "\\draw[line width=1pt, ->] (4.2,0.8) -- (6.2,1.2) node[right] {Dữ liệu là số (số liệu)};"
            "\\draw[line width=1pt, ->] (4.2,0.4) -- (6.2,0.0) node[right] {Dữ liệu không là số có thứ tự};"
            "\\end{tikzpicture}"
            "\\end{center}"
            "Xét tính đúng sai của các luận điểm dùng để đánh giá phát biểu trên:"
        )

        nb_da_1_d = "\\True Phát biểu của bạn học sinh là sai vì tồn tại dữ liệu không là số nhưng vẫn sắp xếp được theo thứ tự"
        nb_da_1_s = "Phát biểu của bạn học sinh là hoàn toàn chính xác vì chỉ có các con số mới sắp xếp được thứ tự"
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = "Theo phân loại dữ liệu, nhóm dữ liệu không là số vẫn có một phân loại nhỏ là dữ liệu không là số có thể sắp thứ tự. Do đó phát biểu của học sinh là sai."

        th_da_1_d = "\\True Dãy dữ liệu ghi %s là một ví dụ phản bác lại phát biểu trên" % ex_text
        th_da_1_s = "Dãy dữ liệu ghi %s là một dãy số liệu" % ex_text
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = "Dãy dữ liệu ghi %s được biểu diễn bằng từ ngữ (không là số) nhưng có thứ bậc rõ ràng (%s), nên bác bỏ được phát biểu trên." % (ex_text, ex_reason)

        vd_da_1_d = "\\True Dãy dữ liệu ghi tên bốn hành tinh (Thủy tinh, Kim tinh, Trái Đất, Hỏa tinh) theo khoảng cách tới Mặt Trời cũng là dữ liệu không là số có sắp thứ tự"
        vd_da_1_s = "Dãy dữ liệu ghi tên bốn hành tinh (Thủy tinh, Kim tinh, Trái Đất, Hỏa tinh) là dãy số liệu"
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = "Tên các hành tinh là từ ngữ (dữ liệu không là số) và có thể sắp xếp theo thứ tự khoảng cách tăng dần tính từ Mặt Trời."

        vdc_da_1_d = "\\True Dữ liệu không là số có thể sắp thứ tự vẫn không thể thực hiện các phép toán cộng, trừ, nhân, chia như dữ liệu số liệu"
        vdc_da_1_s = "Vì có thể sắp xếp thứ tự tăng dần nên dữ liệu không là số có thứ tự cũng thực hiện được phép cộng và tính trung bình cộng như số liệu"
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = "Tính chất sắp xếp thứ bậc không biến dữ liệu chữ thành con số định lượng, nên không thể thực hiện các phép toán đại số trên chúng."

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= count_true_answers(answers) <= 3:
                break

        list_nb_1, list_nb_2 = [nb_da_1], [loigiai_nb_1]
        list_th_1, list_th_2 = [th_da_1], [loigiai_th_1]
        list_vd_1, list_vd_2 = [vd_da_1], [loigiai_vd_1]
        list_vdc_1, list_vdc_2 = [vdc_da_1], [loigiai_vdc_1]

        combined_nb = list(zip(list_nb_1, list_nb_2))
        combined_th = list(zip(list_th_1, list_th_2))
        combined_vd = list(zip(list_vd_1, list_vd_2))
        combined_vdc = list(zip(list_vdc_1, list_vdc_2))

        random.shuffle(combined_nb)
        random.shuffle(combined_th)
        random.shuffle(combined_vd)
        random.shuffle(combined_vdc)

        shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
        shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
        shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
        shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

        content = (
            '\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(shuffled_answers_nb[0]) + '}\n' +
            '{' + str(shuffled_answers_th[0]) + '}\n' +
            '{' + str(shuffled_answers_vd[0]) + '}\n' +
            '{' + str(shuffled_answers_vdc[0]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
            '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
            '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
            '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n'
        )
        return content

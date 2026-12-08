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


def bt_dang2_p2_b1_c5_ds7(self):
    # Dạng 2: Dữ liệu định tính có sắp thứ tự và mã hóa thang đo
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        scales = [
            (["Xuất sắc", "Giỏi", "Khá", "Trung bình", "Yếu"], [5, 4, 3, 2, 1]),
            (["Rất tốt", "Tốt", "Khá", "Đạt", "Chưa đạt"], [10, 8, 6, 4, 2]),
            (["Hoàn thành xuất sắc", "Hoàn thành tốt", "Hoàn thành", "Chưa hoàn thành", "Kém"], [5, 4, 3, 2, 1])
        ]
        levels, scores = random.choice(scales)
        levels_str = "; ".join(levels)
        scores_str = "; ".join(["$%s$" % s for s in scores])

        noidungcauhoi = (
            "Xét tập hợp $M$ gồm các mức đánh giá thu được từ một bảng thống kê chất lượng học tập: $\\{\\text{%s}; \\text{%s}; \\text{%s}; \\text{%s}; \\text{%s}\\}$.\\\\"
            "\\begin{center}"
            "\\begin{tabular}{|c|c|c|c|c|c|}"
            "\\hline\n"
            "\\textbf{Mức đánh giá} & %s & %s & %s & %s & %s \\\\"
            "\\hline\n"
            "\\textbf{Điểm quy ước} & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\"
            "\\hline\n"
            "\\end{tabular}"
            "\\end{center}"
            "Các phát biểu sau đây đúng hay sai?"
            % (levels[0], levels[1], levels[2], levels[3], levels[4],
               levels[0], levels[1], levels[2], levels[3], levels[4],
               scores[0], scores[1], scores[2], scores[3], scores[4])
        )

        nb_da_1_d = "\\True Tập hợp $M$ biểu diễn một dãy dữ liệu không là số (dữ liệu định tính)"
        nb_da_1_s = "Tập hợp $M$ biểu diễn một dãy số liệu (dữ liệu định lượng)"
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = "Các giá trị trong tập hợp $M$ là các từ ngữ đánh giá chất lượng, không phải là các con số đo lường nên đây là dữ liệu không là số (dữ liệu định tính)."

        th_da_1_d = "\\True Ta có thể sắp xếp các phần tử của tập hợp $M$ theo thứ tự giảm dần về mức độ đánh giá"
        th_da_1_s = "Không thể sắp xếp các phần tử của tập hợp $M$ theo thứ tự cao thấp"
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = "Các mức đánh giá có thang bậc từ cao xuống thấp (%s) nên dữ liệu này thuộc loại không là số nhưng có thể sắp thứ tự." % levels_str

        vd_da_1_d = '\\True Khoảng cách chênh lệch thực tế giữa mức "%s" và "%s" không nhất thiết bằng khoảng cách giữa mức "%s" và "%s"' % (levels[0], levels[1], levels[2], levels[3])
        vd_da_1_s = 'Khoảng cách chênh lệch thực tế giữa mức "%s" và "%s" luôn bằng khoảng cách giữa mức "%s" và "%s"' % (levels[0], levels[1], levels[2], levels[3])
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = "Vì dữ liệu định tính chỉ thể hiện thứ bậc tương đối chứ không đo lường chính xác độ lớn bằng đơn vị đo, nên khoảng cách giữa hai mức liên tiếp không nhất thiết bằng nhau."

        vdc_da_1_d = "\\True Nếu quy ước gán các mức trên tương ứng với các điểm số %s thì dữ liệu mới thu được là dãy số liệu" % scores_str
        vdc_da_1_s = "Ngay cả khi quy ước gán các mức trên tương ứng với các điểm số %s thì dữ liệu mới vẫn là dữ liệu không là số" % scores_str
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = "Khi quy ước bằng các điểm số %s mang ý nghĩa thang điểm định lượng (có thể so sánh hơn kém, tính điểm trung bình), dãy dữ liệu mới trở thành dãy số liệu." % scores_str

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

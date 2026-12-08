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


def bt_dang19_p2_b1_c5_ds7(self):
    # Dạng 19 (Thực tế): Khảo sát nhu cầu lắp đặt trạm sạc xe điện tại chung cư
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        floors = random.choice([15, 20, 25])
        apts_per_floor = 10
        sample_per_floor = 2
        total_sample = floors * sample_per_floor

        noidungcauhoi = (
            "Ban quản lý một tòa nhà chung cư gồm $%s$ tầng (mỗi tầng có $%s$ căn hộ, đánh số phòng theo quy tắc: "
            "$2$ chữ số đầu là số tầng, $2$ chữ số sau là số thứ tự căn hộ, ví dụ phòng $0508$ là tầng $5$ căn số $08$) "
            "muốn khảo sát nhu cầu lắp đặt trạm sạc xe điện của toàn bộ cư dân tòa nhà.\\\\"
            "\\begin{center}"
            "\\begin{tabular}{|c|c|c|c|}"
            "\\hline\n"
            "\\textbf{Mã số phòng} & $0508$ & $1204$ & $%s10$ \\\\"
            "\\hline\n"
            "\\textbf{Vị trí tương ứng} & Tầng $5$, căn $08$ & Tầng $12$, căn $04$ & Tầng $%s$, căn $10$ \\\\"
            "\\hline\n"
            "\\end{tabular}"
            "\\end{center}"
            "Xét tính đúng sai của các nhận định sau:"
            % (floors, apts_per_floor, floors, floors)
        )

        nb_da_1_d = "\\True Số hiệu căn hộ ($0508$; $1204$; $%s10$) là dữ liệu không là số vì chỉ dùng để định danh vị trí phòng" % floors
        nb_da_1_s = "Số hiệu căn hộ ($0508$; $1204$; $%s10$) là một dãy số liệu dùng để tính diện tích mặt bằng" % floors
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = "Số hiệu căn hộ là mã số ký hiệu để nhận biết tầng và vị trí căn hộ, không phải số đo đại lượng nên là dữ liệu không là số."

        th_da_1_d = '\\True Câu hỏi "Gia đình bạn dự kiến mua xe điện trong $2$ năm tới không? (Chắc chắn có / Có thể / Không)" thu được dữ liệu không là số, có sắp thứ tự'
        th_da_1_s = 'Câu hỏi "Gia đình bạn dự kiến mua xe điện trong $2$ năm tới không? (Chắc chắn có / Có thể / Không)" thu được dãy số liệu'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ba phương án trả lời "Chắc chắn có", "Có thể", "Không" biểu diễn bằng từ ngữ và thể hiện mức độ khả năng giảm dần nên là dữ liệu không là số, có sắp thứ tự.'

        vd_da_1_d = "\\True Nếu ban quản lý chỉ phát phiếu khảo sát cho các hộ đang gửi xe điện dưới hầm thì kết quả sẽ bị thiên lệch khi đánh giá tỉ lệ ủng hộ chung của toàn tòa nhà"
        vd_da_1_s = "Nếu ban quản lý chỉ phát phiếu khảo sát cho các hộ đang gửi xe điện dưới hầm thì kết quả phản ánh chính xác tỉ lệ ủng hộ của toàn tòa nhà"
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = "Các hộ đang dùng xe điện chắc chắn có nhu cầu cao về trạm sạc, bỏ qua ý kiến của các hộ dùng xe xăng hoặc chưa có xe nên mẫu bị thiên lệch."

        vdc_da_1_d = "\\True Phương án chọn ngẫu nhiên $%s$ căn hộ ở mỗi tầng (tổng cộng $%s$ căn hộ) sẽ đảm bảo tính đại diện tốt hơn việc chỉ hỏi $%s$ căn hộ ở các tầng thấp nhất" % (sample_per_floor, total_sample, total_sample)
        vdc_da_1_s = "Phương án chỉ hỏi $%s$ căn hộ ở các tầng thấp nhất đảm bảo tính đại diện tốt hơn việc chọn ngẫu nhiên $%s$ căn hộ ở mỗi tầng" % (total_sample, sample_per_floor)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = "Chọn ngẫu nhiên $%s$ căn hộ ở mỗi tầng giúp mẫu phân bố đều khắp từ tầng $1$ đến tầng $%s$, đảm bảo tính khách quan và đại diện cho toàn chung cư." % (sample_per_floor, floors)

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
